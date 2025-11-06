# app/api/routes_user.py
from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from datetime import datetime
import time
from app.core.database import SessionLocal
from app.models.models import Student, Subject, Item, Question, Choice, Response
from app.services.evaluator_service import get_next_question, record_answer
from app.core.templates import templates
from werkzeug.security import check_password_hash, generate_password_hash

router = APIRouter()

# Config 
SEM_THRESHOLD = 0.30
MAX_QUESTIONS = 30
TIME_LIMIT_MINUTES = 60
MIN_QUESTIONS = 5

# ---------- Helper checks ----------
def login_required_check(request: Request):
    if not request.session.get("student_id"):
        return False
    return True

# ---------- Student routes ----------

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    # pass session to templates consistently as a dict
    return templates.TemplateResponse("login.html", {"request": request, "session": dict(request.session)})

@router.post("/login")
async def login_action(request: Request):
    form = await request.form()
    student_id = form.get("student_id")
    password = form.get("password")

    db = SessionLocal()
    student = db.query(Student).filter_by(student_id=student_id).first()
    if not student:
        # set flash and redirect
        request.session["flash"] = ["User not found."]
        return RedirectResponse(url="/login", status_code=302)

    if not check_password_hash(student.password, password):
        request.session["flash"] = ["Incorrect password."]
        return RedirectResponse(url="/login", status_code=302)

    # login successful
    request.session.clear()
    request.session["student_id"] = student.student_id
    request.session["is_admin"] = bool(student.is_admin)
    # Clear flash on successful login
    request.session["flash"] = []
    if student.is_admin:
        return RedirectResponse(url="/admin", status_code=302)
    return RedirectResponse(url="/dashboard", status_code=302)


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
    subjects = db.query(Subject).all()
    return templates.TemplateResponse("dashboard.html", {"request": request, "subjects": subjects, "session": dict(request.session)})


@router.get("/start/{subject_code}", name="start")
async def start_test(request: Request, subject_code: str):
    if not login_required_check(request):
        return RedirectResponse(url="/login", status_code=302)
    student_id = request.session["student_id"]

    db = SessionLocal()
    student = db.query(Student).filter_by(student_id=request.session["student_id"]).first()

    # Check if this student already has any responses for this subject
    completed_responses = (
        db.query(Response)
        .join(Response.question)
        .join(Question.item)
        .join(Item.subject)
        .filter(
            Response.student_id == student.id,
            Subject.code == subject_code
        )
        .count()
    )

    if completed_responses > 0:
        # Only set one flash message for retake prevention per redirect
        request.session["flash"] = [f"You have already completed the {subject_code} test and cannot retake it."]
        db.close()
        return RedirectResponse(url="/dashboard", status_code=302)

    # --- Reset session state for a new test session for this subject ---
    # Remove any previous test progress for this subject in the session
    request.session[f"test_start_{subject_code}"] = time.time()
    request.session[f"question_start_time_{subject_code}"] = time.time()
    request.session[f"answered_count_{subject_code}"] = 0
    # Optionally flag that SEM/progress should be reset for this subject attempt
    request.session[f"sem_reset_{subject_code}"] = True

    # Remove any previous responses for this student/subject in the session (if you store them)
    # If you store per-question responses in session, clear those keys.
    # For generality, remove any session keys starting with "response_" and this subject code
    keys_to_remove = [k for k in request.session.keys() if k.startswith(f"response_{subject_code}_")]
    for k in keys_to_remove:
        request.session.pop(k, None)

    # Optionally, reload the student to clear any cached state (if needed)
    # (If SEM/mu are tracked in db, they will be recalculated per new test.)

    # Now fetch the first question
    qdata = get_next_question(student_id, subject_code)
    if not qdata:
        request.session["flash"] = ["No questions available."]
        return RedirectResponse(url="/dashboard", status_code=302)

    return templates.TemplateResponse("test.html", {
        "request": request,
        "q": qdata,
        "subject": subject_code,
        "time_limit": TIME_LIMIT_MINUTES,
        "session": dict(request.session)
    })


@router.post("/answer", name="answer")
async def answer_route(request: Request):
    # Handles form POST from the test page
    if not login_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    student_id = request.session["student_id"]
    subject_code = form.get("subject_code")
    qid = int(form.get("question_id"))
    code = form.get("choice")

    db = SessionLocal()

    # Fetch question and subject code if missing
    if not subject_code:
        question = db.query(Question).filter_by(id=qid).first()
        if question:
            subject_code = question.item.subject.code

    if not subject_code:
        request.session["flash"] = ["Error: Subject not found."]
        return RedirectResponse(url="/dashboard", status_code=302)

    # --- Retrieve student and question instances ---
    student = db.query(Student).filter_by(student_id=student_id).first()
    question = db.query(Question).filter_by(id=qid).first()
    if not student or not question:
        request.session["flash"] = ["Error: Missing student or question."]
        return RedirectResponse(url="/dashboard", status_code=302)

    # Prevent answering if test already completed
    existing = (
        db.query(Response)
        .join(Response.question)
        .join(Question.item)
        .join(Item.subject)
        .filter(Response.student_id == student.id, Subject.code == subject_code)
        .count()
    )
    if existing > 0 and not request.session.get(f"test_start_{subject_code}"):
        request.session["flash"] = ["This test has already been completed."]
        return RedirectResponse(url="/dashboard", status_code=302)

    # --- Measure response time ---
    response_time_start = None
    qstart_key = f"question_start_time_{subject_code}"
    if qstart_key in request.session:
        qstart_raw = request.session.get(qstart_key)
        # qstart_raw should be a float timestamp (time.time()), but tolerate str/iso
        try:
            response_time_start = float(qstart_raw)
        except Exception:
            try:
                # maybe stored as ISO string
                response_time_start = datetime.fromisoformat(qstart_raw).timestamp()
            except Exception:
                response_time_start = None
        # clear it for next question
        request.session.pop(qstart_key, None)

    # --- Determine correctness ---
    is_correct = any(c.code == code and c.is_correct for c in question.choices)

    # --- Record answer via service ---
    # record_answer returns {'mu':..., 'sem':..., ...}
    result = record_answer(
        student=student,
        question=question,
        is_correct=is_correct,
        db=db,
        lin=None,  # service will manage linucb instance/persistence
        response_time_start=response_time_start,
        choice_code=code
    )

    # --- Compute number of questions answered in this session ---
    db.commit()
    db.refresh(student)
    current_sem = round(student.sem or result.get("sem", 0.0), 3)
    student = db.query(Student).filter_by(student_id=student_id).first()
    # compute answered count using relationship-safe joins (avoid duplicate alias errors)
    test_start_key = f"test_start_{subject_code}"
    # Always count all responses for this student/subject (avoid time filter issues)
    questions_answered = (
        db.query(Response)
        .join(Response.question)
        .join(Question.item)
        .join(Item.subject)
        .filter(
            Response.student_id == student.id,
            Subject.code == subject_code
        )
        .count()
    )

    # --- Stopping criteria checks ---
    should_stop = False
    stop_reason = ""
    if questions_answered >= MIN_QUESTIONS and current_sem <= SEM_THRESHOLD:
        should_stop = True
        stop_reason = f"Precision threshold reached (SEM={current_sem:.3f} ≤ {SEM_THRESHOLD})"
    elif questions_answered >= MAX_QUESTIONS:
        should_stop = True
        stop_reason = f"Maximum number of questions reached ({MAX_QUESTIONS})"
    else:
        test_start_ts = request.session.get(test_start_key)
        if test_start_ts:
            try:
                start_dt = datetime.fromtimestamp(float(test_start_ts))
            except Exception:
                start_dt = datetime.fromisoformat(test_start_ts)
            elapsed_time = datetime.now() - start_dt
            if elapsed_time.total_seconds() > TIME_LIMIT_MINUTES * 60:
                should_stop = True
                stop_reason = f"Time limit reached ({TIME_LIMIT_MINUTES} minutes)"

    # --- Handle test completion ---
    if should_stop:
        test_start_ts = request.session.pop(test_start_key, None)
        duration_minutes = 0
        if test_start_ts:
            try:
                start_dt = datetime.fromtimestamp(float(test_start_ts))
            except Exception:
                start_dt = datetime.fromisoformat(test_start_ts)
            duration = datetime.now() - start_dt
            duration_minutes = int(duration.total_seconds() / 60)

        request.session["flash"] = [f"Test completed: {stop_reason}"]
        return templates.TemplateResponse("result.html", {
            "request": request,
            "session": dict(request.session),
            "mu": round(result.get("mu", 0.0), 2),
            "sem": current_sem,
            "subject": subject_code,
            "questions_answered": questions_answered,
            "stop_reason": stop_reason,
            "duration_minutes": duration_minutes,
            "sem_threshold": SEM_THRESHOLD,
            "max_questions": MAX_QUESTIONS
        })

    # --- Otherwise continue to next question ---
    next_q = get_next_question(student_id, subject_code)
    if not next_q:
        request.session.pop(test_start_key, None)
        duration_minutes = 0
        request.session["flash"] = ["Test completed: No more items available in the question bank."]
        return templates.TemplateResponse("result.html", {
            "request": request,
            "session": dict(request.session),
            "mu": round(result.get("mu", 0.0), 2),
            "sem": current_sem,
            "subject": subject_code,
            "questions_answered": questions_answered,
            "stop_reason": "Item bank exhausted.",
            "duration_minutes": duration_minutes,
            "sem_threshold": SEM_THRESHOLD,
            "max_questions": MAX_QUESTIONS
        })

    # --- Update session timer for next question ---
    request.session[f"question_start_time_{subject_code}"] = time.time()


    test_start_ts = request.session.get(test_start_key)
    time_remaining = TIME_LIMIT_MINUTES
    if test_start_ts:
        try:
            start_dt = datetime.fromtimestamp(float(test_start_ts))
        except Exception:
            start_dt = datetime.fromisoformat(test_start_ts)
        elapsed = datetime.now() - start_dt
        time_remaining = TIME_LIMIT_MINUTES - int(elapsed.total_seconds() / 60)
        time_remaining = max(0, time_remaining)

    # --- Flash progress ---
    request.session["flash"] = []

    return templates.TemplateResponse("test.html", {
        "request": request,
        "q": next_q,
        "subject": subject_code,
        "time_limit": TIME_LIMIT_MINUTES,
        "time_remaining": time_remaining,
        "questions_answered": questions_answered,
        "max_questions": MAX_QUESTIONS,
        "current_sem": current_sem,
        "sem_threshold": SEM_THRESHOLD,
        "session": dict(request.session)
    })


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
    db.commit()
    db.close()

    request.session["flash"] = ["Password updated successfully."]
    return RedirectResponse(url="/dashboard", status_code=303)