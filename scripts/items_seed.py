# seed_questions.py
import random
from datetime import datetime
from database import SessionLocal, engine
from app.models.models import Base, Subject, Item, Question, Choice

# Ensure tables exist
Base.metadata.create_all(bind=engine)
db = SessionLocal()

# --- Config ---
subjects = [
    ("ENG_TEST", "English"),
    ("MATH_TEST", "Mathematics"),
    ("SCI_TEST", "Science")
]
num_items_per_subject = 67

# --- Insert Subjects ---
for code, name in subjects:
    existing = db.query(Subject).filter_by(code=code).first()
    if not existing:
        db.add(Subject(code=code, name=name))
db.commit()
print("✅ Subjects added.")

# --- Generate Placeholder Items + Questions ---
for code, name in subjects:
    subject = db.query(Subject).filter_by(code=code).first()

    for i in range(1, num_items_per_subject + 1):
        # Unique item number
        no_butir = i

        # Skip duplicates
        if db.query(Item).filter_by(subject_id=subject.id, no_butir_soal=no_butir).first():
            continue

        # Random psychometric parameters
        diff = round(random.uniform(0.2, 0.8), 2)
        discr = round(random.uniform(0.5, 1.5), 2)

        item = Item(
            no_butir_soal=no_butir,
            subject_id=subject.id,
            difficulty=diff,
            discrimination=discr,
            difficulty_cluster="auto"
        )
        db.add(item)
        db.commit()

        # Create question
        q_text = f"({subject.code}) Placeholder Question #{no_butir}"
        question = Question(item_id=item.id, text=q_text)
        db.add(question)
        db.commit()

        # Add 4 dummy choices (A–D)
        correct_letter = random.choice(["A", "B", "C", "D"])
        for code_opt in ["A", "B", "C", "D"]:
            db.add(Choice(
                question_id=question.id,
                code=code_opt,
                text=f"Option {code_opt} for Q{no_butir}",
                is_correct=(code_opt == correct_letter)
            ))
        db.commit()

print(" Placeholder questions generated successfully!")
db.close()