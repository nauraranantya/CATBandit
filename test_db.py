# test_db.py
from app.models.models import SessionLocal, SessionLog
db = SessionLocal()
row = SessionLog(
    session_id="test_session_1",
    student_id="student_1",
    subject="math",
    item_id="Butir_1",
    step=1,
    correct=True,
    reward=0.5,
    ability=0.1,
    sem=0.9
)
db.add(row)
db.commit()
db.close()
print("Inserted test row.")