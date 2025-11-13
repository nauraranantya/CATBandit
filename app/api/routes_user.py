# app/api/routes_user.py
from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from datetime import datetime
import time
import uuid
import math
from app.core.database import SessionLocal
from app.models.models import Student, Subject, Item, Question, Choice, Response
from app.services.evaluator_service import get_next_question, record_answer, PRIOR_VAR
from app.core.templates import templates
from werkzeug.security import check_password_hash, generate_password_hash

router = APIRouter()

# Config 
SEM_THRESHOLD = 0.15
MAX_QUESTIONS = 40
TIME_LIMIT_MINUTES = 60
MIN_QUESTIONS = 5
DEFAULT_PRIOR_VAR = PRIOR_VAR  # from evaluator_service

# ---------- Helper checks ----------
def login_required_check(request: Request):
    if not request.session.get("student_id"):
        return False
    return True

# ---------- Student routes ----------

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, "session": dict(request.session)})

@router.post("/login")
async def login_action(request: Request):
    form = await request.form()
    student_id = form.get("student_id")
    password = form.get("password")

    db = SessionLocal()
    try:
        student = db.query(Student).filter_by(student_id=student_id).first()
        if not student:
            request.session["flash"] = ["User not found."]
            return RedirectResponse(url="/login", status_code=302)

        if not check_password_hash(student.password, password):
            request.session["flash"] = ["Incorrect password."]
            return RedirectResponse(url="/login", status_code=302)

        # login successful
        request.session.clear()
        request.session["student_id"] = student.student_id
        request.session["is_admin"] = bool(student.is_admin)
        request.session["flash"] = []
        if student.is_admin:
            return RedirectResponse(url="/admin", status_code=302)
        return RedirectResponse(url="/dashboard", status_code=302)
    finally:
        db.close()


@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    request.session["flash"] = ["You have been logged out."]
    return RedirectResponse(url="/login", status_code=302)


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request):
    if not login_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    try:
        subjects = db.query(Subject).all()
        return templates.TemplateResponse("dashboard.html", {"request": request, "subjects": subjects, "session": dict(request.session)})
    finally:
        db.close()


@router.get("/start/{subject_code}", name="start")
async def start_test(request: Request, subject_code: str):
    if not login_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    try:
        student = db.query(Student).filter_by(student_id=request.session["student_id"]).first()
        subject = db.query(Subject).filter_by(code=subject_code).first()
        if not student or not subject:
            request.session["flash"] = ["Invalid subject or student."]
            return RedirectResponse(url="/dashboard", status_code=302)

        # Prevent retake: if student has any response records for that subject, block.
        completed_responses = (
            db.query(Response)
            .join(Response.question)
            .join(Question.item)
            .filter(Response.student_id == student.id, Item.subject_id == subject.id)
            .count()
        )
        if completed_responses > 0:
            request.session["flash"] = [f"You have already completed the {subject_code} test and cannot retake it."]
            return RedirectResponse(url="/dashboard", status_code=302)

        # Generate new session id and reset per-subject session state
        session_id = str(uuid.uuid4())
        request.session[f"session_{subject_code}"] = session_id
        request.session[f"answered_count_{subject_code}"] = 0
        request.session[f"test_start_{subject_code}"] = time.time()
        request.session[f"question_start_time_{subject_code}"] = None
        request.session[f"sem_reset_{subject_code}"] = True

        # Reset student's measurement uncertainty for this fresh test (keep mu continuous)
        student.var = float(DEFAULT_PRIOR_VAR)
        student.sem = float(math.sqrt(DEFAULT_PRIOR_VAR))
        db.add(student)
        db.commit()

        # Fetch first question
        qdata = get_next_question(student.student_id, subject_code)
        if not qdata:
            request.session["flash"] = ["No questions available."]
            return RedirectResponse(url="/dashboard", status_code=302)

        # set per-question start time now
        request.session[f"question_start_time_{subject_code}"] = time.time()

        return templates.TemplateResponse("test.html", {
            "request": request,
            "q": qdata,
            "subject": subject_code,
            "time_limit": TIME_LIMIT_MINUTES,
            "session": dict(request.session)
        })
    finally:
        db.close()


@router.post("/answer", name="answer")
async def answer_route(request: Request):
    if not login_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    student_id = request.session["student_id"]
    subject_code = form.get("subject_code")
    qid = int(form.get("question_id"))
    code = form.get("choice")

    db = SessionLocal()
    try:
        # discover subject if missing
        if not subject_code:
            question = db.query(Question).filter_by(id=qid).first()
            if question:
                subject_code = question.item.subject.code

        if not subject_code:
            request.session["flash"] = ["Error: Subject not found."]
            return RedirectResponse(url="/dashboard", status_code=302)

        student = db.query(Student).filter_by(student_id=student_id).first()
        question = db.query(Question).filter_by(id=qid).first()
        if not student or not question:
            request.session["flash"] = ["Error: Missing student or question."]
            return RedirectResponse(url="/dashboard", status_code=302)

        # If there's no active test session and no test_start, block as completed/expired
        if not request.session.get(f"test_start_{subject_code}") and not request.session.get(f"session_{subject_code}"):
            request.session["flash"] = ["This test has already been completed or the session expired."]
            return RedirectResponse(url="/dashboard", status_code=302)

        # measure response time using saved per-question start
        response_time_start = None
        qstart_key = f"question_start_time_{subject_code}"
        if qstart_key in request.session and request.session.get(qstart_key):
            qstart_raw = request.session.get(qstart_key)
            try:
                response_time_start = float(qstart_raw)
            except Exception:
                try:
                    response_time_start = datetime.fromisoformat(str(qstart_raw)).timestamp()
                except Exception:
                    response_time_start = None

        # correctness
        is_correct = any(c.code == code and c.is_correct for c in question.choices)

        # call record_answer (service will manage LinUCB)
        result = record_answer(
            student=student,
            question=question,
            is_correct=is_correct,
            db=db,
            lin=None,
            response_time_start=response_time_start,
            choice_code=code,
            subject_code=subject_code,
            request=request
        )

        # commit and refresh student
        db.commit()
        db.refresh(student)

        # count answers for this subject (persisted responses)
        questions_answered = (
            db.query(Response)
            .join(Response.question)
            .join(Question.item)
            .filter(Response.student_id == student.id, Item.subject_id == question.item.subject_id)
            .count()
        )
        request.session[f"answered_count_{subject_code}"] = questions_answered

        current_sem = float(student.sem if student.sem is not None else math.sqrt(DEFAULT_PRIOR_VAR))

        # stopping conditions
        should_stop = False
        stop_reason = ""
        if questions_answered >= MIN_QUESTIONS and current_sem <= SEM_THRESHOLD:
            should_stop = True
            stop_reason = f"Precision threshold reached (SEM={current_sem:.3f} ≤ {SEM_THRESHOLD})"
        elif questions_answered >= MAX_QUESTIONS:
            should_stop = True
            stop_reason = f"Maximum number of questions reached ({MAX_QUESTIONS})"

        # compute duration
        test_start_key = f"test_start_{subject_code}"
        test_start_ts = request.session.get(test_start_key)
        duration_minutes = 0
        if test_start_ts:
            try:
                start_dt = datetime.fromtimestamp(float(test_start_ts))
                elapsed = datetime.now() - start_dt
                duration_minutes = int(elapsed.total_seconds() / 60)
            except Exception:
                pass

        if should_stop:
            # finalize: remove session keys so retake prevention sees completed_responses next time
            request.session.pop(qstart_key, None)
            request.session.pop(test_start_key, None)
            request.session.pop(f"session_{subject_code}", None)
            request.session.pop(f"answered_count_{subject_code}", None)

            return templates.TemplateResponse("result.html", {
                "request": request,
                "session": dict(request.session),
                "mu": round(student.mu, 3),
                "sem": round(current_sem, 3),
                "subject": subject_code,
                "questions_answered": questions_answered,
                "stop_reason": stop_reason,
                "duration_minutes": duration_minutes,
                "sem_threshold": SEM_THRESHOLD,
                "max_questions": MAX_QUESTIONS,
            })

        # prepare next question
        next_q = get_next_question(student_id, subject_code)
        if not next_q:
            request.session["flash"] = ["No more questions available."]
            # also clear session state for this subject (completed)
            request.session.pop(qstart_key, None)
            request.session.pop(test_start_key, None)
            request.session.pop(f"session_{subject_code}", None)
            return RedirectResponse(url="/dashboard", status_code=302)

        # set next question start timestamp
        request.session[f"question_start_time_{subject_code}"] = time.time()

        # progress numbers
        sem_progress = ((1.0 - current_sem) / (1.0 - SEM_THRESHOLD)) * 100 if SEM_THRESHOLD < 1.0 else 0
        question_progress = (questions_answered / MAX_QUESTIONS) * 100
        time_remaining = TIME_LIMIT_MINUTES
        if test_start_ts:
            try:
                start_dt = datetime.fromtimestamp(float(test_start_ts))
                elapsed = datetime.now() - start_dt
                time_remaining = TIME_LIMIT_MINUTES - int(elapsed.total_seconds() / 60)
                time_remaining = max(0, time_remaining)
            except Exception:
                pass

        return templates.TemplateResponse("test.html", {
            "request": request,
            "q": next_q,
            "subject": subject_code,
            "time_limit": TIME_LIMIT_MINUTES,
            "time_remaining": time_remaining,
            "questions_answered": questions_answered,
            "max_questions": MAX_QUESTIONS,
            "current_sem": round(current_sem, 3),
            "sem_threshold": SEM_THRESHOLD,
            "sem_progress": round(sem_progress, 1),
            "session": dict(request.session)
        })
    finally:
        db.close()


@router.get("/change-password", name="change_password")
async def change_password_page(request: Request):
    if not request.session.get("student_id"):
        return RedirectResponse(url="/login", status_code=302)
    return templates.TemplateResponse("change_password.html", {"request": request, "session": dict(request.session)})


@router.post("/change-password", name="change_password_post")
async def change_password_action(
    request: Request,
    current_password: str = Form(...),
    new_password: str = Form(...),
    confirm_password: str = Form(...)
):
    if not request.session.get("student_id"):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    try:
        student = db.query(Student).filter_by(student_id=request.session["student_id"]).first()

        if not check_password_hash(student.password, current_password):
            request.session["flash"] = ["Current password incorrect."]
            return RedirectResponse(url="/change-password", status_code=303)

        if new_password != confirm_password:
            request.session["flash"] = ["Passwords do not match."]
            return RedirectResponse(url="/change-password", status_code=303)

        if len(new_password) < 6:
            request.session["flash"] = ["Password must be at least 6 characters."]
            return RedirectResponse(url="/change-password", status_code=303)

        student.password = generate_password_hash(new_password)
        db.add(student)
        db.commit()
        request.session["flash"] = ["Password updated successfully."]
        return RedirectResponse(url="/dashboard", status_code=303)
    finally:
        db.close()