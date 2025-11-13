# app/api/routes_admin.py
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy import func, case
from sqlalchemy.orm import joinedload
from werkzeug.security import generate_password_hash
from app.core.database import SessionLocal
from app.models.models import Base, Student, Subject, Item, Question, Choice, TestSession, Response
from app.core.templates import templates
import math

router = APIRouter()

# Admin check helper (use in each route)
def admin_required_check(request: Request):
    if not request.session.get("student_id"):
        return False
    if not request.session.get("is_admin"):
        return False
    return True

# --- Admin dashboard ---
@router.get("/admin", name = "admin_dashboard")
async def admin_dashboard(request: Request):
    if not admin_required_check(request):
        request.session.setdefault("flash", []).append("Access denied: Admins only.")
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    total_students = db.query(Student).count()
    total_questions = db.query(Question).count()
    total_subjects = db.query(Subject).count()
    total_responses = db.query(Response).count()

    recent_tests = (
        db.query(Response, Student, Subject)
        .join(Student, Response.student_id == Student.id)
        .join(Question, Response.question_id == Question.id)
        .join(Item, Question.item_id == Item.id)
        .join(Subject, Item.subject_id == Subject.id)
        .order_by(Response.id.desc())
        .limit(10)
        .all()
    )

    subject_stats = (
        db.query(Subject.code, Subject.name, func.count(Question.id).label('question_count'))
        .join(Item, Subject.id == Item.subject_id)
        .join(Question, Item.id == Question.item_id)
        .group_by(Subject.id)
        .all()
    )

    student_stats = (
        db.query(
            Student.student_id,
            Student.mu,
            Student.var,
            func.count(Response.id).label('total_responses')
        )
        .outerjoin(Response, Student.id == Response.student_id)
        .filter(Student.is_admin == False)
        .group_by(Student.id)
        .all()
    )

    stats = {
        'total_students': total_students,
        'total_questions': total_questions,
        'total_subjects': total_subjects,
        'total_responses': total_responses,
        'recent_tests': recent_tests,
        'subject_stats': subject_stats,
        'student_stats': student_stats
    }

    return templates.TemplateResponse("admin_dashboard.html", {"request": request, "stats": stats, "session": dict(request.session)})


# --- Questions list ---
@router.get("/admin/questions", name="admin_questions_list")
async def admin_questions_list(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    
    # Pagination parameters
    page = int(request.query_params.get("page", 1))
    page_size = 50
    offset = (page - 1) * page_size

    # Eager-load Item and Subject for efficient queries
    questions = (
        db.query(Question)
        .options(
            joinedload(Question.item).joinedload(Item.subject)
        )
        .order_by(Question.id)
        .offset(offset)
        .limit(page_size)
        .all()
    )

    total_questions = db.query(Question).count()
    total_pages = max(1, (total_questions + page_size - 1) // page_size)
    subjects = db.query(Subject).all()

    return templates.TemplateResponse("admin_questions.html", {
        "request": request,
        "questions": questions,
        "subjects": subjects,
        "page": page,
        "page_size": page_size,
        "total_questions": total_questions,
        "total_pages": total_pages,
        "session": dict(request.session)
    })


@router.get("/admin/questions/add", name = "admin_questions_add")
async def admin_questions_add_get(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    subjects = db.query(Subject).all()
    return templates.TemplateResponse(
        "admin_questions_form.html",
        {"request": request, "subjects": subjects, "question": None, "session": dict(request.session)}
    )


@router.post("/admin/questions/add")
async def admin_questions_add_post(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    subject_code = form.get("subject", "").strip().upper()
    butir_no = form.get("no_butir_soal", "").strip()
    text = form.get("text", "").strip()
    correct_answer = form.get("correct_answer", "").strip().upper()
    options = {
        "A": form.get("choice_A", "").strip(),
        "B": form.get("choice_B", "").strip(),
        "C": form.get("choice_C", "").strip(),
        "D": form.get("choice_D", "").strip(),
    }

    db = SessionLocal()
    subject = db.query(Subject).filter_by(code=subject_code).first()
    if not subject:
        request.session.setdefault("flash", []).append(f"Subject code '{subject_code}' not found.")
        return RedirectResponse(url="/admin/questions/add", status_code=302)

    try:
        butir_int = int(butir_no)
    except ValueError:
        request.session.setdefault("flash", []).append("Item number must be an integer.")
        return RedirectResponse(url="/admin/questions/add", status_code=302)

    item = db.query(Item).filter_by(subject_id=subject.id, no_butir_soal=butir_int).first()
    if not item:
        request.session.setdefault("flash", []).append(f"No matching item found for subject {subject_code} and item {butir_int}.")
        return RedirectResponse(url="/admin/questions/add", status_code=302)

    question = Question(item_id=item.id, text=text)
    db.add(question)
    db.flush()
    for code, text_choice in options.items():
        if text_choice:
            db.add(Choice(question_id=question.id, code=code, text=text_choice, is_correct=(code == correct_answer)))
    db.commit()
    request.session.setdefault("flash", []).append("Question added successfully!")
    return RedirectResponse(url="/admin/questions", status_code=302)


@router.get("/admin/questions/edit/{question_id}", name = "admin_questions_edit")
async def admin_questions_edit_get(request: Request, question_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    question = db.query(Question).filter_by(id=question_id).first()
    if not question:
        request.session.setdefault("flash", []).append("Question not found.")
        return RedirectResponse(url="/admin/questions", status_code=302)

    item = db.query(Item).filter_by(id=question.item_id).first()
    subject = db.query(Subject).filter_by(id=item.subject_id).first()
    choices = db.query(Choice).filter_by(question_id=question.id).all()

    question_data = {
        "id": question.id,
        "subject_code": subject.code,
        "no_butir_soal": item.no_butir_soal,
        "text": question.text,
        "choices": {c.code: c.text for c in choices},
        "correct_answer": next((c.code for c in choices if c.is_correct), "A")
    }

    subjects = db.query(Subject).all()
    return templates.TemplateResponse(
        "admin_questions_form.html",
        {"request": request, "subjects": subjects, "question": question_data, "session": dict(request.session)}
    )


@router.post("/admin/questions/edit/{question_id}")
async def admin_questions_edit_post(request: Request, question_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    db = SessionLocal()
    question = db.query(Question).filter_by(id=question_id).first()
    if not question:
        request.session.setdefault("flash", []).append("Question not found.")
        return RedirectResponse(url="/admin/questions", status_code=302)

    choices = db.query(Choice).filter_by(question_id=question.id).all()
    question.text = form.get("text", "").strip()
    correct_answer = form.get("correct_answer", "").strip().upper()
    for choice in choices:
        new_text = form.get(f"choice_{choice.code}", "").strip()
        if new_text:
            choice.text = new_text
            choice.is_correct = (choice.code == correct_answer)
    db.commit()
    request.session.setdefault("flash", []).append("Question updated successfully!")
    return RedirectResponse(url="/admin/questions", status_code=302)


@router.post("/admin/questions/delete/{question_id}")
async def admin_questions_delete(request: Request, question_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    question = db.query(Question).filter_by(id=question_id).first()
    if not question:
        request.session.setdefault("flash", []).append("Question not found.")
        return RedirectResponse(url="/admin/questions", status_code=302)

    db.query(Choice).filter_by(question_id=question_id).delete()
    db.query(Response).filter_by(question_id=question_id).delete()
    db.delete(question)
    db.commit()
    request.session.setdefault("flash", []).append("Question deleted successfully!")
    return RedirectResponse(url="/admin/questions", status_code=302)


# --- Students CRUD ---
@router.get("/admin/students", name="admin_students_list")
async def admin_students_list(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    students = (
        db.query(
            Student,
            func.count(Response.id).label('total_responses'),
            func.sum(case((Response.is_correct == True, 1), else_=0)).label('correct_responses')
        )
        .outerjoin(Response, Student.id == Response.student_id)
        .group_by(Student.id)
        .all()
    )
    return templates.TemplateResponse("admin_students_list.html", {"request": request, "students": students, "session": dict(request.session)})


@router.get("/admin/students/add", name="admin_students_add")
async def admin_students_add_get(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)
    return templates.TemplateResponse("admin_students_form.html", {"request": request, "student": None, "session": dict(request.session)})


@router.post("/admin/students/add")
async def admin_students_add_post(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    student_id = form.get("student_id", "").strip()
    password = form.get("password", "")
    is_admin = bool(form.get("is_admin"))

    db = SessionLocal()
    if db.query(Student).filter_by(student_id=student_id).first():
        request.session.setdefault("flash", []).append("Student already exists.")
        return RedirectResponse(url="/admin/students/add", status_code=302)

    hashed_pw = generate_password_hash(password)
    new_student = Student(student_id=student_id, password=hashed_pw, is_admin=is_admin)
    db.add(new_student)
    db.commit()
    request.session.setdefault("flash", []).append("Student added successfully!")
    return RedirectResponse(url="/admin/students", status_code=302)


@router.get("/admin/students/edit/{student_db_id}", name="admin_students_edit")
async def admin_students_edit_get(request: Request, student_db_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        request.session.setdefault("flash", []).append("Student not found.")
        return RedirectResponse(url="/admin/students", status_code=302)
    return templates.TemplateResponse("admin_students_form.html", {"request": request, "student": student, "session": dict(request.session)})


@router.post("/admin/students/edit/{student_db_id}")
async def admin_students_edit_post(request: Request, student_db_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    form = await request.form()
    db = SessionLocal()
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        request.session.setdefault("flash", []).append("Student not found.")
        return RedirectResponse(url="/admin/students", status_code=302)

    new_password = form.get("password")
    if new_password:
        student.password = generate_password_hash(new_password)
    student.is_admin = bool(form.get("is_admin"))
    db.commit()
    request.session.setdefault("flash", []).append("Student updated successfully!")
    return RedirectResponse(url="/admin/students", status_code=302)


@router.post("/admin/students/delete/{student_db_id}")
async def admin_students_delete(request: Request, student_db_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        request.session.setdefault("flash", []).append("Student not found.")
        return RedirectResponse(url="/admin/students", status_code=302)

    db.query(Response).filter_by(student_id=student.id).delete()
    db.delete(student)
    db.commit()
    request.session.setdefault("flash", []).append("Student deleted successfully!")
    return RedirectResponse(url="/admin/students", status_code=302)


@router.post("/admin/students/reset/{student_db_id}")
async def admin_students_reset(request: Request, student_db_id: int):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        request.session.setdefault("flash", []).append("Student not found.")
        return RedirectResponse(url="/admin/students", status_code=302)

    student.mu = 0.0
    student.var = 1.0
    db.query(Response).filter_by(student_id=student.id).delete()
    db.commit()
    request.session.setdefault("flash", []).append(f"Student {student.student_id} reset successfully!")
    return RedirectResponse(url="/admin/students", status_code=302)


# --- Analytics / Reports ---
@router.get("/admin/analytics", response_class=HTMLResponse, name="admin_analytics")
async def admin_analytics(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    total_students = db.query(Student).filter_by(is_admin=False).count()
    total_responses = db.query(Response).count()
    avg_accuracy = db.query(func.avg(case((Response.is_correct == True, 1.0), else_=0.0))).scalar() or 0

    students_ability = db.query(Student.mu, Student.var).filter_by(is_admin=False).all()

    subject_performance = (
        db.query(
            Subject.code,
            Subject.name,
            func.count(Response.id).label('total_responses'),
            func.avg(case((Response.is_correct == True, 1.0), else_=0.0)).label('accuracy'),
            func.avg(Student.mu).label('avg_ability')
        )
        .join(Item, Subject.id == Item.subject_id)
        .join(Question, Item.id == Question.item_id)
        .join(Response, Question.id == Response.question_id)
        .join(Student, Response.student_id == Student.id)
        .group_by(Subject.id)
        .all()
    )

    items_stats_query = (
        db.query(Item.difficulty, Item.discrimination, Subject.code)
        .join(Subject, Item.subject_id == Subject.id)
        .filter(Item.difficulty.isnot(None))
        .all()
    )

    items_stats = [
        {
            "difficulty": float(i[0]) if i[0] is not None else None,
            "discrimination": float(i[1]) if i[1] is not None else None,
            "subject": i[2]
        }
        for i in items_stats_query
    ]

    response_timeline = (
        db.query(
            func.date(Response.created_at).label('date'),
            func.count(Response.id).label('count')
        )
        .group_by(func.date(Response.created_at))
        .order_by(func.date(Response.created_at).desc())
        .limit(30)
        .all()
    )

    avg_response_time = db.query(func.avg(Response.response_time)).scalar() or 0
    avg_entropy_reduction = db.query(func.avg(Response.entropy_reduction)).scalar() or 0

    analytics = {
        'total_students': total_students,
        'total_responses': total_responses,
        'avg_accuracy': round(avg_accuracy * 100, 2),
        'avg_response_time': round(avg_response_time, 2),
        'avg_entropy_reduction': round(avg_entropy_reduction, 4),
        'students_ability': students_ability,
        'subject_performance': subject_performance,
        'items_stats': items_stats,
        'response_timeline': response_timeline
    }

    return templates.TemplateResponse("admin_analytics.html", {"request": request, "analytics": analytics, "session": dict(request.session)})


@router.get("/admin/student-report/{student_login_id}", response_class=HTMLResponse)
async def admin_student_report(request: Request, student_login_id: str):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    db = SessionLocal()
    student = db.query(Student).filter_by(student_id=student_login_id).first()
    if not student:
        request.session.setdefault("flash", []).append("Student not found.")
        return RedirectResponse(url="/admin/students", status_code=302)

    responses = (
        db.query(Response, Question, Item, Subject)
        .join(Question, Response.question_id == Question.id)
        .join(Item, Question.item_id == Item.id)
        .join(Subject, Item.subject_id == Subject.id)
        .filter(Response.student_id == student.id)
        .order_by(Response.id)
        .all()
    )

    total_responses = len(responses)
    correct_responses = sum(1 for r, _, _, _ in responses if r.is_correct)
    accuracy = (correct_responses / total_responses * 100) if total_responses > 0 else 0

    subject_breakdown = {}
    for resp, quest, item, subj in responses:
        if subj.code not in subject_breakdown:
            subject_breakdown[subj.code] = {
                'name': subj.name,
                'total': 0,
                'correct': 0,
                'difficulties': []
            }
        subject_breakdown[subj.code]['total'] += 1
        if resp.is_correct:
            subject_breakdown[subj.code]['correct'] += 1
        subject_breakdown[subj.code]['difficulties'].append(item.difficulty)

    report = {
        'student': student,
        'total_responses': total_responses,
        'correct_responses': correct_responses,
        'accuracy': round(accuracy, 2),
        'current_ability': round(student.mu, 3),
        'current_sem': round(math.sqrt(student.var), 3),
        'subject_breakdown': subject_breakdown,
        'responses': responses
    }

    return templates.TemplateResponse(
        "admin_student_report.html",
        {"request": request, "report": report, "session": dict(request.session)}
    )


@router.get("/admin/config", response_class=HTMLResponse, name="admin_config")
async def admin_config(request: Request):
    if not admin_required_check(request):
        return RedirectResponse(url="/login", status_code=302)

    config = {
        'sem_threshold': 0.30,
        'max_questions': 30,
        'time_limit_minutes': 60,
        'min_questions': 5
    }
    return templates.TemplateResponse("admin_config.html", {"request": request, "config": config, "session": dict(request.session)})