# app/services/evaluator_service.py
import time
import math
import pathlib
import json
from datetime import datetime
import uuid
from app.core.database import SessionLocal
from app.models.models import Student, Item, Question, Choice, Response, Subject
from linucb import LinUCB, LinUCBConfig
import numpy as np

CHECKPOINT_PATH = "checkpoints/linucb_state.json"
DEFAULT_ALPHA = 0.7
# context vector: [difficulty, discrimination, student.mu, sqrt(student.var)]
DEFAULT_D = 4
PRIOR_VAR = 0.25  # starting prior variance for SEM/uncertainty (adjustable)


def _load_or_init_linucb(db):
    """
    Load LinUCB checkpoint if exists, otherwise initialize with all item ids
    and the DEFAULT_D dimension. Return LinUCB instance.
    """
    if pathlib.Path(CHECKPOINT_PATH).exists():
        try:
            lin = LinUCB.load(CHECKPOINT_PATH)
            return lin
        except Exception as e:
            print("[evaluator_service] Failed to load checkpoint, reinitializing:", e)

    arms = [str(i.id) for i in db.query(Item).all()]
    cfg = LinUCBConfig(alpha=DEFAULT_ALPHA, d=DEFAULT_D, arms=arms, checkpoint_path=CHECKPOINT_PATH)
    lin = LinUCB(cfg)
    return lin


def calculate_entropy(variance):
    """
    Differential entropy of Gaussian: H = 0.5 * ln(2πeσ²)
    Return non-negative float.
    """
    if variance <= 0:
        return 0.0
    return 0.5 * (1.0 + math.log(2.0 * math.pi) + math.log(variance))


def get_next_question(student_id, subject_code):
    db = SessionLocal()
    try:
        db.expire_all()
        student = db.query(Student).filter_by(student_id=student_id).first()
        subject = db.query(Subject).filter_by(code=subject_code).first()
        if not student or not subject:
            return None

        # items not yet answered by student in this subject
        answered_item_ids = {
            q.item_id
            for q in (
                db.query(Question)
                .join(Response, Response.question_id == Question.id)
                .join(Item, Question.item_id == Item.id)
                .filter(Response.student_id == student.id, Item.subject_id == subject.id)
                .all()
            )
        }

        items = (
            db.query(Item)
            .filter(Item.subject_id == subject.id)
            .filter(~Item.id.in_(answered_item_ids) if answered_item_ids else True)
            .all()
        )

        if not items:
            return None

        contexts = {}
        for i in items:
            diff = float(i.difficulty or 0.0)
            disc = float(i.discrimination or 1.0)
            mu = float(student.mu or 0.5)
            var = float(student.var or PRIOR_VAR)
            contexts[str(i.id)] = np.array([diff, disc, mu, math.sqrt(max(var, 1e-6))], dtype=float)

        d = len(next(iter(contexts.values())))
        lin = _load_or_init_linucb(db)

        # if dimensions mismatch reinit LinUCB with correct d while preserving arms if possible
        if lin.cfg.d != d:
            cfg = LinUCBConfig(alpha=lin.cfg.alpha, d=d, arms=list(lin.A.keys()), checkpoint_path=CHECKPOINT_PATH)
            lin = LinUCB(cfg)
            # allow adapting to the new arms below

        chosen_arm, ucb_info = lin.select(contexts)
        chosen_item = db.query(Item).filter_by(id=int(chosen_arm)).first()

        # Compose question payload
        question = db.query(Question).filter_by(item_id=int(chosen_arm)).first()
        if not question:
            return None
        choices = [{"code": c.code, "text": c.text} for c in question.choices]

        # return choice codes and metadata
        return {
            "question_id": question.id,
            "text": question.text,
            "choices": choices,
            "mu": float(student.mu or 0.5),
            "sem": float(math.sqrt(student.var or PRIOR_VAR)),
            "ucb_info": ucb_info,
            "item_id": int(chosen_arm),
        }
    finally:
        db.close()


def record_answer(student, question, is_correct, db, lin=None,
                  response_time_start=None, choice_code=None,
                  subject_code: str = None, request=None):
    """
    Record an answer, update LinUCB and student ability, and persist response metadata.

    - db: open SQLAlchemy session (caller must provide and will not be closed here)
    - returns dict {mu, sem, reward, response_time, entropy_reduction}
    """

    if db is None:
        raise ValueError("db session must be provided to record_answer")

    reward = 1.0 if is_correct else 0.0

    # --- compute response time (seconds) using provided start timestamp ---
    response_time = None
    if response_time_start:
        try:
            # If caller passed the float timestamp (seconds since epoch)
            response_time = max(0.0, time.time() - float(response_time_start))
        except Exception:
            try:
                response_time = max(0.0, time.time() - datetime.fromisoformat(str(response_time_start)).timestamp())
            except Exception:
                response_time = None

    # --- prior variance & entropy ---
    old_var = float(student.var if (student.var is not None) else PRIOR_VAR)
    old_entropy = calculate_entropy(old_var)

    # Build feature vector (x) — make sure order matches LinUCB expectations
    x = np.array([
        float(question.item.difficulty or 0.0),
        float(question.item.discrimination or 1.0),
        float(student.mu if student.mu is not None else 0.5),
        float(math.sqrt(max(old_var, 1e-6)))
    ], dtype=float)

    arm = str(question.item.id)

    # --- ensure lin exists: load checkpoint or instantiate with arms from DB ---
    if lin is None:
        if pathlib.Path(CHECKPOINT_PATH).exists():
            try:
                lin = LinUCB.load(CHECKPOINT_PATH)
            except Exception as e:
                print(f"[record_answer] failed to load linucb checkpoint: {e}; creating new instance")
                all_arms = [str(i.id) for i in db.query(Item).all()]
                lin = LinUCB(LinUCBConfig(alpha=DEFAULT_ALPHA, d=len(x), arms=all_arms))
        else:
            all_arms = [str(i.id) for i in db.query(Item).all()]
            lin = LinUCB(LinUCBConfig(alpha=DEFAULT_ALPHA, d=len(x), arms=all_arms))

    # --- Update student's mu (continuous) and variance using an IRT-inspired Bayesian-ish update ---
    old_mu = float(student.mu if (student.mu is not None) else 0.5)

    # count student's prior responses for this subject (for learning_rate)
    n_answers = db.query(Response).filter(Response.student_id == student.id).count() + 1

    item_difficulty = float(question.item.difficulty or 0.5)
    discrimination = float(question.item.discrimination or 1.0)

    # expected prob given current theta (simple logistic)
    expected_prob = 1.0 / (1.0 + math.exp(-discrimination * (old_mu - item_difficulty)))

    prediction_error = reward - expected_prob
    # learning rate decreases with more answers but scales with discrimination
    learning_rate = float(discrimination) / (n_answers + 2.0)
    new_mu = old_mu + learning_rate * prediction_error
    # keep mu continuous in [0,1]
    new_mu = max(0.0, min(1.0, new_mu))
    student.mu = float(new_mu)

    # Update variance (posterior variance using precision-add)
    # Fisher info approx ~ discrimination^2
    information_gain = discrimination ** 2
    prior_precision = 1.0 / old_var if old_var > 0 else 1.0 / PRIOR_VAR
    posterior_precision = prior_precision + information_gain
    new_var = 1.0 / posterior_precision
    student.var = float(new_var)
    student.sem = float(math.sqrt(max(new_var, 1e-6)))

    # --- calculate entropy reduction (information gained) ---
    new_entropy = calculate_entropy(new_var)
    entropy_reduction = max(0.0, old_entropy - new_entropy)

    # modulate entropy reduction by response_time (fast answers increase effective info)
    if response_time is not None:
        # speed factor decreases slightly with log(response_time); clamp to [0.6, 1.4]
        rt_factor = max(0.6, min(1.4, 1.0 - 0.05 * math.log1p(response_time)))
        entropy_reduction *= rt_factor

    # store entropy in linucb object too
    if not hasattr(lin, "entropy_values") or lin.entropy_values is None:
        lin.entropy_values = []
    lin.entropy_values.append(new_entropy)

    # --- Update LinUCB (which internally handles response_time / entropy reward) ---
    lin.update(arm, x, reward, response_time=response_time, entropy_reduction=entropy_reduction)

    # persist lin checkpoint (best-effort)
    try:
        lin.save(CHECKPOINT_PATH)
    except Exception as e:
        print(f"[record_answer] warning: failed to save linucb checkpoint: {e}")

    # --- Persist Response row, ensuring start_time/end_time are datetime objects ---
    session_id = None
    start_ts = None
    end_dt = datetime.now()

    if request is not None and subject_code:
        session_id = request.session.get(f"session_{subject_code}")
        # prefer per-question start time, otherwise test-level start
        qstart = request.session.get(f"question_start_time_{subject_code}") or request.session.get(f"test_start_{subject_code}")
        if qstart:
            try:
                start_dt = datetime.fromtimestamp(float(qstart))
            except Exception:
                try:
                    start_dt = datetime.fromisoformat(str(qstart))
                except Exception:
                    start_dt = datetime.now()
        else:
            start_dt = datetime.now()
    else:
        start_dt = datetime.now()

    resp = Response(
        session_id=session_id,
        student_id=student.id,
        question_id=question.id,
        choice_code=choice_code or "?",
        is_correct=is_correct,
        start_time=start_dt,
        end_time=end_dt,
        created_at=datetime.utcnow(),
        response_time=float(response_time) if response_time is not None else None,
        entropy_reduction=float(entropy_reduction),
    )

    db.add(resp)
    # persist updated student as well
    db.add(student)
    db.commit()

    # debug log
    print(f"Response time: {response_time if response_time is not None else 'N/A'}s | Entropy Δ: {entropy_reduction:.4f} (var: {old_var:.4f}→{new_var:.4f})")

    return {
        "mu": student.mu,
        "sem": student.sem,
        "reward": reward,
        "response_time": response_time,
        "entropy_reduction": entropy_reduction,
        "session_id": session_id,
    }