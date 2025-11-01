# evaluate_db.py
from datetime import datetime
from database import SessionLocal
from models import Student, Item, Question, Choice, Response, TestSession, Subject
from linucb import LinUCB, LinUCBConfig
import numpy as np
import math

db = SessionLocal()
_linucb_state = {}

D = 4
ALPHA = 0.7

def get_linucb(subject_code):
    if subject_code not in _linucb_state:
        arms = [str(i.id) for i in db.query(Item).join(Subject).filter(Subject.code == subject_code).all()]
        cfg = LinUCBConfig(alpha=ALPHA, d=D, arms=arms)
        _linucb_state[subject_code] = LinUCB(cfg)
    return _linucb_state[subject_code]


def get_next_question(student_id, subject_code):
    db.expire_all()
    
    student = db.query(Student).filter_by(student_id=student_id).first()
    subject = db.query(Subject).filter_by(code=subject_code).first()
    if not student or not subject:
        return None

    answered_ids = {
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
        .filter(~Item.id.in_(answered_ids) if answered_ids else True)
        .all()
    )

    if not items:
        return None

    contexts = {
        str(i.id): np.array([
            i.difficulty or 0.0,
            i.discrimination or 1.0,
            student.mu,
            math.sqrt(student.var)
        ])
        for i in items
    }

    cfg = LinUCBConfig(alpha=ALPHA, d=D, arms=list(contexts.keys()))
    linucb = LinUCB(cfg)

    chosen_arm, ucb_values = linucb.select(contexts)
    chosen_item = db.query(Item).filter_by(id=int(chosen_arm)).first()
    
    # LOG DETAILED SELECTION INFO
    print(f"\n=== LinUCB Selection ===")
    print(f"Student μ={student.mu:.2f}, σ={math.sqrt(student.var):.2f}")
    print(f"Chosen Item ID: {chosen_arm}, Difficulty: {chosen_item.difficulty:.2f}")
    print(f"UCB Values: {sorted(ucb_values.items(), key=lambda x: x[1], reverse=True)[:3]}")
    print(f"Item difficulties available: {sorted([i.difficulty for i in items])}")
    print("========================\n")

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


def record_answer(student_id, question_id, choice_code):
    student = db.query(Student).filter_by(student_id=student_id).first()
    question = db.query(Question).filter_by(id=question_id).first()
    correct = db.query(Choice).filter_by(question_id=question_id, is_correct=True).first()

    is_correct = correct and correct.code == choice_code
    response = Response(student_id=student.id, question_id=question.id, choice_code=choice_code, is_correct=is_correct)
    db.add(response)

    mu, var = student.mu, student.var
    diff = question.item.difficulty or 0.5
    discr = question.item.discrimination or 1.0
    p = 1 / (1 + math.exp(-3 * (mu - diff)))
    fisher = (3**2) * p * (1 - p) * (discr**2)
    new_var = 1 / (1 / var + fisher)
    new_mu = mu + new_var * 3 * discr * ((1 if is_correct else 0) - p)

    student.mu, student.var = new_mu, new_var
    db.commit()

    lin = get_linucb(question.item.subject.code)
    x = np.array([question.item.difficulty or 0.0, question.item.discrimination or 1.0, mu, math.sqrt(var)])
    lin.update(str(question.item.id), x, 1.0 if is_correct else 0.0)

    return {"is_correct": is_correct, "mu": new_mu, "sem": math.sqrt(new_var)}