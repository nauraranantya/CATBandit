# app/services/evaluator_service.py
import time
import math
import pathlib
import json
from datetime import datetime
from app.core.database import SessionLocal
from app.models.models import Student, Item, Question, Choice, Response
from linucb import LinUCB, LinUCBConfig
import numpy as np

CHECKPOINT_PATH = "checkpoints/linucb_state.json"
DEFAULT_ALPHA = 0.7
# context vector: [difficulty, discrimination, student.mu, sqrt(student.var)]
DEFAULT_D = 4

def _load_or_init_linucb(db):
    """
    Load LinUCB checkpoint if exists, otherwise initialize with all item ids
    and the DEFAULT_D dimension. Return LinUCB instance.
    """
    if pathlib.Path(CHECKPOINT_PATH).exists():
        try:
            lin = LinUCB.load(CHECKPOINT_PATH)
            # if saved d != DEFAULT_D, keep loaded d (assume saved state is authoritative)
            return lin
        except Exception as e:
            print("[evaluator_service] Failed to load checkpoint, reinitializing:", e)

    arms = [str(i.id) for i in db.query(Item).all()]
    cfg = LinUCBConfig(alpha=DEFAULT_ALPHA, d=DEFAULT_D, arms=arms, checkpoint_path=CHECKPOINT_PATH)
    lin = LinUCB(cfg)
    return lin

def get_next_question(student_id, subject_code):
    db = SessionLocal()
    db.expire_all()
    student = db.query(Student).filter_by(student_id=student_id).first()

    from app.models.models import Subject
    subject = db.query(Subject).filter_by(code=subject_code).first()
    if not student or not subject:
        return None

    # items not yet answered by student in this subject
    answered_item_ids = {
        q.item_id
        for q in db.query(Question)
        .join(Response, Response.question_id == Question.id)
        .join(Item, Question.item_id == Item.id)
        .filter(Response.student_id == student.id, Item.subject_id == subject.id)
        .all()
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
        mu = float(student.mu or 0.0)
        var = float(student.var or 0.2)
        contexts[str(i.id)] = np.array([diff, disc, mu, math.sqrt(var)], dtype=float)

    d = len(next(iter(contexts.values())))
    lin = _load_or_init_linucb(db)
    if lin.cfg.d != d:
        cfg = LinUCBConfig(alpha=lin.cfg.alpha, d=d, arms=list(contexts.keys()), checkpoint_path=CHECKPOINT_PATH)
        lin = LinUCB(cfg)

    chosen_arm, ucb_info = lin.select(contexts)
    chosen_item = db.query(Item).filter_by(id=int(chosen_arm)).first()

    print(f"=== LinUCB Selection ===")
    print(f"Student μ={student.mu:.2f}, σ={math.sqrt(student.var):.2f}")
    print(f"Chosen Item ID: {chosen_arm}, Difficulty: {chosen_item.difficulty if chosen_item else 'N/A'}")
    print(f"========================")

    question = db.query(Question).filter_by(item_id=int(chosen_arm)).first()
    if not question:
        return None

    choices = [{"code": c.code, "text": c.text} for c in question.choices]
    return {
        "question_id": question.id,
        "text": question.text,
        "choices": choices,
        "mu": student.mu,
        "sem": math.sqrt(student.var),
    }

def record_answer(student, question, is_correct, db, lin=None, response_time_start=None, choice_code=None):
    """
    Record an answer, update LinUCB model, and update student ability metrics.
    Expects:
      - student: Student ORM instance
      - question: Question ORM instance
      - is_correct: bool
      - db: SessionLocal() session
      - lin: optional LinUCB instance or None (function will handle)
      - response_time_start: float timestamp (seconds since epoch) or None
      - choice_code: optional the code of selected choice
    Returns dict with updated 'mu' and 'sem'.
    """
    reward = 1.0 if is_correct else 0.0

    # compute response time
    response_time = None
    if response_time_start:
        try:
            response_time = time.time() - float(response_time_start)
        except Exception:
            response_time = None

    # prepare feature vector
    diff = float(question.item.difficulty or 0.0)
    disc = float(question.item.discrimination or 1.0)
    mu = float(student.mu or 0.0)
    var = float(student.var or 0.2)

    # Always use exactly 4 features: [difficulty, discrimination, mu, sqrt(var)]
    x = np.array([diff, disc, mu, math.sqrt(var)], dtype=float)
    arm = str(question.item.id)

    # load or init linucb
    linucb = _load_or_init_linucb(db)

    # ensure arm exists and dimension matches
    if arm not in linucb.A:
        # initialize the arm with identity matrix of correct size
        linucb.A[arm] = np.eye(linucb.cfg.d)
        linucb.b[arm] = np.zeros((linucb.cfg.d,))
        print(f"[LinUCB] Arm {arm} reinitialized with dimension {linucb.cfg.d}")

    # small protective check: if x dimension != linucb.cfg.d, reshape/trim/pad
    if x.shape[0] != linucb.cfg.d:
        # adjust x to expected dimension: pad zeros or truncate
        new_d = linucb.cfg.d
        new_x = np.zeros((new_d,), dtype=float)
        new_x[:min(len(x), new_d)] = x[:min(len(x), new_d)]
        x = new_x
        print(f"[evaluator_service] Adjusted feature vector to d={new_d}")

    # --- Compute entropy reduction (based on performance stability) ---
    if not linucb.entropy_values:
        linucb.entropy_values.append(1.0)  # initial uncertainty

    old_entropy = linucb.entropy_values[-1]
    # Simulate uncertainty shrinking faster on consistent correct answers
    entropy_decay = 0.9 if is_correct else 0.98
    new_entropy = max(0.01, old_entropy * entropy_decay)
    entropy_reduction = max(0.0, old_entropy - new_entropy)
    linucb.entropy_values.append(new_entropy)

    # update model
    linucb.update(arm, x, reward, response_time=response_time, entropy_reduction=entropy_reduction)

    # update student ability (mu and var/sem)
    student.mu = float(linucb.estimate_mean(student.mu or 0.0, reward))
    # Adaptive variance update based on answer correctness and entropy change
    if is_correct:
        # shrink variance proportionally to confidence gain
        entropy_factor = 1.0 - (entropy_reduction or 0.05)
        student.var = max(0.02, student.var * (0.97 * entropy_factor))
    else:
        # wrong answers slightly increase uncertainty
        # Models a sharper uncertainty rise after wrong answers, following adaptive testing literature
        student.var = min(0.3, student.var * 1.15)

    # compute SEM from var and number of answers
    n_answers = db.query(Response).filter(Response.student_id == student.id).count() + 1
    sem = linucb.estimate_sem(student.var, n_answers)
    student.sem = sem

    # record response
    resp = Response(
        student_id=student.id,
        question_id=question.id,
        choice_code=choice_code or "?",
        is_correct=is_correct,
        response_time=response_time
    )
    db.add(resp)
    db.commit()

    # persist linucb state periodically (here we save every update)
    try:
        linucb.save(linucb.cfg.checkpoint_path)
    except Exception as e:
        print("[evaluator_service] Failed to save linucb checkpoint:", e)

    print(f"Response time: {response_time if response_time is not None else 'N/A'}s | Entropy Δ: {entropy_reduction:.4f}")

    return {
        "mu": student.mu,
        "sem": sem,
        "reward": reward,
        "response_time": response_time,
        "entropy_reduction": entropy_reduction
    }