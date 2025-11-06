from fastapi import APIRouter
from app.services.evaluator_service import get_next_question, record_answer

router = APIRouter()

@router.get("/next-question/{student_id}/{subject_code}")
def next_question(student_id: str, subject_code: str):
    result = get_next_question(student_id, subject_code)
    if not result:
        return {"message": "No more questions"}
    return result

@router.post("/record-answer")
def record_answer_route(data: dict):
    return record_answer(
        student_id=data["student_id"],
        question_id=data["question_id"],
        choice_code=data["choice_code"]
    )