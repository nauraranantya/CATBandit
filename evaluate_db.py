import math
import random
import numpy as np
from sqlalchemy.orm import sessionmaker
from models import Base, Student, Question, Response
from linucb import LinUCB, LinUCBConfig
from sqlalchemy import create_engine

# =========================================================
# DATABASE CONNECTION
# =========================================================
DATABASE_URL = "sqlite:///adaptive_test.db"  # or your Supabase URL
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

# =========================================================
# LINUCB + ADAPTIVE TEST SETTINGS
# =========================================================
ALPHA = 0.7                 # exploration parameter for LinUCB
FEATURE_DIM = 4             # difficulty, discrimination, mu, sem
LOGISTIC_K = 3.0            # steepness for P(correct)
SEM_THRESHOLD = 0.30        # stop criterion
MAX_ITEMS = 20              # max items per student
RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)
random.seed(RANDOM_SEED)

# =========================================================
# UTILITY FUNCTIONS
# =========================================================
def sigmoid(x: float) -> float:
    return 1.0 / (1.0 + math.exp(-x))

def gaussian_entropy(var: float) -> float:
    return 0.5 * math.log(2 * math.pi * math.e * var)

def kl_gaussian(mu_q, var_q, mu_p, var_p):
    return 0.5 * (math.log(var_p / var_q) + (var_q + (mu_q - mu_p) ** 2) / var_p - 1.0)

# =========================================================
# LOAD OR INITIALIZE LINUCB MODEL
# =========================================================
linucb_cfg = LinUCBConfig(alpha=ALPHA, d=FEATURE_DIM)
linucb_model = None

def init_linucb(questions):
    global linucb_model
    linucb_cfg.arms = [str(q.id) for q in questions]
    linucb_model = LinUCB(linucb_cfg)

# =========================================================
# MAIN FUNCTIONS
# =========================================================
def get_next_question(student_id: str):
    """
    Selects the next question using LinUCB given the student's current state.
    Returns a dict for rendering in test.html
    """
    db = SessionLocal()

    # Fetch student
    student = db.query(Student).filter_by(student_id=student_id).first()
    if not student:
        raise ValueError(f"Student {student_id} not found")

    # Initialize student ability if first time
    if student.mu is None:
        student.mu = 0.5
        student.var = 1.0
        db.commit()

    mu = student.mu
    var = student.var
    sem = math.sqrt(var)

    # Stop if SEM threshold reached or max items reached
    responses = db.query(Response).filter_by(student_id=student_id).count()
    if sem < SEM_THRESHOLD or responses >= MAX_ITEMS:
        db.close()
        return None

    # Load questions
    questions = db.query(Question).all()
    if not questions:
        db.close()
        return None

    # Initialize LinUCB model if not yet done
    global linucb_model
    if linucb_model is None:
        init_linucb(questions)

    # Build context vectors for each question
    contexts = {}
    for q in questions:
        if db.query(Response).filter_by(student_id=student_id, question_id=q.id).first():
            continue  # skip answered items
        x = np.array([q.difficulty, q.discrimination, mu, sem])
        contexts[str(q.id)] = x

    if not contexts:
        db.close()
        return None

    # Choose next question with LinUCB
    chosen_arm, _ = linucb_model.select(contexts)
    chosen_q = db.query(Question).filter_by(id=int(chosen_arm)).first()

    progress = (responses / MAX_ITEMS) * 100

    question_payload = {
        "student_id": student_id,
        "question_text": chosen_q.text,
        "options": [chosen_q.opt_a, chosen_q.opt_b, chosen_q.opt_c, chosen_q.opt_d],
        "question_id": chosen_q.id,
        "current_step": responses + 1,
        "total": MAX_ITEMS,
        "sem": sem,
        "progress": progress,
    }

    db.close()
    return question_payload


def record_answer(data: dict):
    """
    Records student response and updates ability + LinUCB model.
    Returns next question payload or None if finished.
    """
    db = SessionLocal()
    student_id = data["student_id"]
    question_id = int(data["question_id"])
    answer = data["answer"]

    student = db.query(Student).filter_by(student_id=student_id).first()
    question = db.query(Question).filter_by(id=question_id).first()

    if not student or not question:
        db.close()
        return None

    # Determine correctness
    correct = 1 if answer == question.correct_opt else 0

    mu, var = student.mu, student.var
    sem = math.sqrt(var)

    # Bayesian update (1-PL logistic model)
    p_pred = sigmoid(LOGISTIC_K * (mu - question.difficulty))
    fisher = (LOGISTIC_K ** 2) * p_pred * (1 - p_pred)
    denom = (1.0 / var + fisher)
    var_new = 1.0 / denom if denom > 0 else var * 0.999
    mu_new = mu + var_new * LOGISTIC_K * (correct - p_pred)

    # Info-based reward (entropy reduction)
    entropy_before = gaussian_entropy(var)
    entropy_after = gaussian_entropy(var_new)
    info_reward = entropy_before - entropy_after

    # Update LinUCB model
    if linucb_model:
        x_vec = np.array([question.difficulty, question.discrimination, mu, sem])
        linucb_model.update(str(question.id), x_vec, info_reward)

    # Record response
    response = Response(
        student_id=student_id,
        question_id=question.id,
        correct=bool(correct),
        chosen_option=answer
    )
    db.add(response)

    # Update student stats
    student.mu = mu_new
    student.var = var_new
    db.commit()

    db.close()

    # Select next question
    return get_next_question(student_id)


def get_student_result(student_id: str):
    """Compute final ability estimate and SEM for the student."""
    db = SessionLocal()
    student = db.query(Student).filter_by(student_id=student_id).first()

    if not student:
        db.close()
        return {"message": "Student not found"}

    responses = db.query(Response).filter_by(student_id=student_id).all()
    total_q = len(responses)
    total_correct = sum(1 for r in responses if r.correct)

    result = {
        "student_id": student_id,
        "mu": student.mu,
        "sem": math.sqrt(student.var),
        "total_questions": total_q,
        "total_correct": total_correct,
    }

    db.close()
    return result