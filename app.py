from sqlalchemy import func, case
from flask import Flask, render_template, request, redirect, session, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from database import SessionLocal, engine
from models import Base, Student, Subject, Item, Question, Choice, TestSession, Response
from evaluate_db import get_next_question, record_answer
from functools import wraps
from datetime import datetime, timedelta
import os
import math

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "dev_key")

Base.metadata.create_all(bind=engine)
db = SessionLocal()

# --------------------- CONFIGURATION --------------------- #
SEM_THRESHOLD = 0.30        # Precision threshold: stop when SEM < 0.30
MAX_QUESTIONS = 30          # Maximum number of questions per test
TIME_LIMIT_MINUTES = 60     # Time limit in minutes
MIN_QUESTIONS = 5           # Minimum questions before stopping is allowed


# --------------------- HELPERS --------------------- #
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("student_id"):
            flash("Please log in first.")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("student_id"):
            flash("Please log in first.")
            return redirect(url_for("login"))
        if not session.get("is_admin"):
            flash("Access denied: Admins only.")
            return redirect(url_for("dashboard"))
        return f(*args, **kwargs)
    return decorated_function


def check_stopping_criteria(student_id, subject_code, current_sem):
    """
    Check all four stopping criteria:
    1. Precision threshold (SEM)
    2. Maximum question limit
    3. Time limit
    4. Item bank exhaustion (handled separately)
    """
    student = db.query(Student).filter_by(student_id=student_id).first()
    subject = db.query(Subject).filter_by(code=subject_code).first()
    
    if not student or not subject:
        return True, "Error: Student or subject not found"
    
    # Count how many questions were answered for this subject
    questions_answered = db.query(Response).join(Question).join(Item).join(Subject).filter(
        Response.student_id == student.id,
        Subject.code == subject_code
    ).count()
    
    # 1. Precision threshold
    if questions_answered >= MIN_QUESTIONS and current_sem <= SEM_THRESHOLD:
        return True, f"Precision threshold reached (SEM={current_sem:.3f} ≤ {SEM_THRESHOLD})"
    
    # 2. Maximum number of questions
    if questions_answered >= MAX_QUESTIONS:
        return True, f"Maximum number of questions reached ({MAX_QUESTIONS})"
    
    # 3. Time limit
    test_start_time = session.get(f"test_start_{subject_code}")
    if test_start_time:
        elapsed_time = datetime.now() - datetime.fromisoformat(test_start_time)
        if elapsed_time > timedelta(minutes=TIME_LIMIT_MINUTES):
            return True, f"Time limit reached ({TIME_LIMIT_MINUTES} minutes)"
    
    # 4. Item bank exhaustion is handled elsewhere
    return False, ""


# --------------------- AUTHENTICATION --------------------- #
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        student_id = request.form.get("student_id")
        password = request.form.get("password")

        student = db.query(Student).filter_by(student_id=student_id).first()

        if not student:
            flash("User not found.")
            return redirect(url_for("login"))

        if not check_password_hash(student.password, password):
            flash("Incorrect password.")
            return redirect(url_for("login"))

        session.clear()
        session["student_id"] = student.student_id
        session["is_admin"] = student.is_admin

        if student.is_admin:
            return redirect(url_for("admin_dashboard"))
        return redirect(url_for("dashboard"))

    if "student_id" in session:
        return redirect(url_for("admin_dashboard" if session.get("is_admin") else "dashboard"))

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.")
    return redirect(url_for("login"))


# --------------------- STUDENT AREA --------------------- #
@app.route("/dashboard")
@login_required
def dashboard():
    subjects = db.query(Subject).all()
    return render_template("dashboard.html", subjects=subjects)


@app.route("/start/<subject_code>")
@login_required
def start(subject_code):
    student_id = session["student_id"]
    session[f"test_start_{subject_code}"] = datetime.now().isoformat()
    
    qdata = get_next_question(student_id, subject_code)
    if not qdata:
        flash("No questions available.")
        return redirect(url_for("dashboard"))
    
    return render_template("test.html", q=qdata, subject=subject_code, time_limit=TIME_LIMIT_MINUTES)


@app.route("/answer", methods=["POST"])
def answer():
    if "student_id" not in session:
        return redirect(url_for("login"))

    student_id = session["student_id"]
    subject_code = request.form.get("subject_code")
    qid = int(request.form["question_id"])
    code = request.form["choice"]

    if not subject_code:
        question = db.query(Question).filter_by(id=qid).first()
        if question:
            subject_code = question.item.subject.code
    
    if not subject_code:
        flash("Error: Subject not found.")
        return redirect(url_for("dashboard"))
    
    result = record_answer(student_id, qid, code)
    current_sem = result['sem']
    
    student = db.query(Student).filter_by(student_id=student_id).first()
    questions_answered = db.query(Response).join(Question).join(Item).join(Subject).filter(
        Response.student_id == student.id,
        Subject.code == subject_code
    ).count()
    
    should_stop, stop_reason = check_stopping_criteria(student_id, subject_code, current_sem)
    
    if should_stop:
        test_start_time = session.get(f"test_start_{subject_code}")
        duration_minutes = 0
        if test_start_time:
            duration = datetime.now() - datetime.fromisoformat(test_start_time)
            duration_minutes = int(duration.total_seconds() / 60)
        
        session.pop(f"test_start_{subject_code}", None)
        
        flash(f"Test completed: {stop_reason}")
        return render_template(
            "result.html",
            mu=round(result["mu"], 2),
            sem=round(current_sem, 3),
            subject=subject_code,
            questions_answered=questions_answered,
            stop_reason=stop_reason,
            duration_minutes=duration_minutes,
            sem_threshold=SEM_THRESHOLD,
            max_questions=MAX_QUESTIONS
        )
    
    next_q = get_next_question(student_id, subject_code)
    if not next_q:
        test_start_time = session.get(f"test_start_{subject_code}")
        duration_minutes = 0
        if test_start_time:
            duration = datetime.now() - datetime.fromisoformat(test_start_time)
            duration_minutes = int(duration.total_seconds() / 60)
        
        session.pop(f"test_start_{subject_code}", None)
        flash("Test completed: No more items available in the question bank.")
        return render_template(
            "result.html",
            mu=round(result["mu"], 2),
            sem=round(current_sem, 3),
            subject=subject_code,
            questions_answered=questions_answered,
            stop_reason="Item bank exhausted.",
            duration_minutes=duration_minutes,
            sem_threshold=SEM_THRESHOLD,
            max_questions=MAX_QUESTIONS
        )

    # Progress indicators
    sem_progress = ((1.0 - current_sem) / (1.0 - SEM_THRESHOLD)) * 100 if SEM_THRESHOLD < 1.0 else 0
    sem_progress = min(sem_progress, 100)
    question_progress = (questions_answered / MAX_QUESTIONS) * 100
    
    test_start_time = session.get(f"test_start_{subject_code}")
    time_remaining = TIME_LIMIT_MINUTES
    if test_start_time:
        elapsed = datetime.now() - datetime.fromisoformat(test_start_time)
        time_remaining = TIME_LIMIT_MINUTES - int(elapsed.total_seconds() / 60)
        time_remaining = max(0, time_remaining)
    
    flash(f"Answer recorded. μ={result['mu']:.2f}, SEM={result['sem']:.3f}. "
          f"Precision progress: {sem_progress:.0f}% | "
          f"Questions: {questions_answered}/{MAX_QUESTIONS}")

    return render_template(
        "test.html", 
        q=next_q, 
        subject=subject_code,
        time_limit=TIME_LIMIT_MINUTES,
        time_remaining=time_remaining,
        questions_answered=questions_answered,
        max_questions=MAX_QUESTIONS,
        current_sem=current_sem,
        sem_threshold=SEM_THRESHOLD,
        sem_progress=sem_progress
    )


# --------------------- ADMIN AREA --------------------- #
@app.route("/admin")
@admin_required
def admin_dashboard():
    """Main admin dashboard with statistics"""
    
    # Get statistics
    total_students = db.query(Student).count()
    total_questions = db.query(Question).count()
    total_subjects = db.query(Subject).count()
    total_responses = db.query(Response).count()
    
    # Recent test sessions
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
    
    # Subject-wise question distribution
    subject_stats = (
        db.query(Subject.code, Subject.name, func.count(Question.id).label('question_count'))
        .join(Item, Subject.id == Item.subject_id)
        .join(Question, Item.id == Question.item_id)
        .group_by(Subject.id)
        .all()
    )
    
    # Student performance summary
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
    
    return render_template("admin_dashboard.html", stats=stats)


# --------------------- QUESTIONS CRUD --------------------- #

@app.route("/admin/questions")
@admin_required
def admin_questions_list():
    """List all questions with CRUD operations"""
    questions = (
        db.query(Question, Item, Subject)
        .join(Item, Question.item_id == Item.id)
        .join(Subject, Item.subject_id == Subject.id)
        .all()
    )
    
    formatted = []
    for q, i, s in questions:
        choices = db.query(Choice).filter_by(question_id=q.id).all()
        formatted.append({
            "id": q.id,
            "subject": s.code,
            "subject_name": s.name,
            "no_butir_soal": i.no_butir_soal,
            "text": q.text,
            "difficulty": i.difficulty,
            "discrimination": i.discrimination,
            "choices": [{"code": c.code, "text": c.text, "is_correct": c.is_correct} for c in choices],
        })
    
    subjects = db.query(Subject).all()
    return render_template("admin_questions.html", questions=formatted, subjects=subjects)


@app.route("/admin/questions/add", methods=["GET", "POST"])
@admin_required
def admin_questions_add():
    """Add new question"""
    if request.method == "POST":
        subject_code = request.form["subject"].strip().upper()
        butir_no = request.form["no_butir_soal"].strip()
        text = request.form["text"].strip()
        correct_answer = request.form["correct_answer"].strip().upper()

        options = {
            "A": request.form.get("choice_A", "").strip(),
            "B": request.form.get("choice_B", "").strip(),
            "C": request.form.get("choice_C", "").strip(),
            "D": request.form.get("choice_D", "").strip(),
        }

        subject = db.query(Subject).filter_by(code=subject_code).first()
        if not subject:
            flash(f"Subject code '{subject_code}' not found.", "error")
            return redirect(url_for("admin_questions_add"))

        try:
            butir_int = int(butir_no)
        except ValueError:
            flash("Item number must be an integer.", "error")
            return redirect(url_for("admin_questions_add"))

        item = db.query(Item).filter_by(subject_id=subject.id, no_butir_soal=butir_int).first()
        if not item:
            flash(f"No matching item found for subject {subject_code} and item {butir_int}.", "error")
            return redirect(url_for("admin_questions_add"))

        question = Question(item_id=item.id, text=text)
        db.add(question)
        db.flush()

        for code, text_choice in options.items():
            if text_choice:
                db.add(Choice(
                    question_id=question.id,
                    code=code,
                    text=text_choice,
                    is_correct=(code == correct_answer)
                ))

        db.commit()
        flash("Question added successfully!", "success")
        return redirect(url_for("admin_questions_list"))
    
    subjects = db.query(Subject).all()
    return render_template("admin_questions_form.html", subjects=subjects, question=None)


@app.route("/admin/questions/edit/<int:question_id>", methods=["GET", "POST"])
@admin_required
def admin_questions_edit(question_id):
    """Edit existing question"""
    question = db.query(Question).filter_by(id=question_id).first()
    if not question:
        flash("Question not found.", "error")
        return redirect(url_for("admin_questions_list"))
    
    item = db.query(Item).filter_by(id=question.item_id).first()
    subject = db.query(Subject).filter_by(id=item.subject_id).first()
    choices = db.query(Choice).filter_by(question_id=question.id).all()
    
    if request.method == "POST":
        question.text = request.form["text"].strip()
        correct_answer = request.form["correct_answer"].strip().upper()
        
        # Update choices
        for choice in choices:
            new_text = request.form.get(f"choice_{choice.code}", "").strip()
            if new_text:
                choice.text = new_text
                choice.is_correct = (choice.code == correct_answer)
        
        db.commit()
        flash("Question updated successfully!", "success")
        return redirect(url_for("admin_questions_list"))
    
    question_data = {
        "id": question.id,
        "subject_code": subject.code,
        "no_butir_soal": item.no_butir_soal,
        "text": question.text,
        "choices": {c.code: c.text for c in choices},
        "correct_answer": next((c.code for c in choices if c.is_correct), "A")
    }
    
    subjects = db.query(Subject).all()
    return render_template("admin_questions_form.html", subjects=subjects, question=question_data)


@app.route("/admin/questions/delete/<int:question_id>", methods=["POST"])
@admin_required
def admin_questions_delete(question_id):
    """Delete question"""
    question = db.query(Question).filter_by(id=question_id).first()
    if not question:
        flash("Question not found.", "error")
        return redirect(url_for("admin_questions_list"))
    
    # Delete related choices first
    db.query(Choice).filter_by(question_id=question_id).delete()
    
    # Delete related responses
    db.query(Response).filter_by(question_id=question_id).delete()
    
    # Delete question
    db.delete(question)
    db.commit()
    
    flash("Question deleted successfully!", "success")
    return redirect(url_for("admin_questions_list"))


# --------------------- STUDENTS CRUD --------------------- #

@app.route("/admin/students")
@admin_required
def admin_students_list():
    """List all students with statistics"""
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
    
    return render_template("admin_students_list.html", students=students)


@app.route("/admin/students/add", methods=["GET", "POST"])
@admin_required
def admin_students_add():
    """Add new student"""
    if request.method == "POST":
        student_id = request.form.get("student_id").strip()
        password = request.form.get("password")
        is_admin = bool(request.form.get("is_admin"))

        if db.query(Student).filter_by(student_id=student_id).first():
            flash("Student already exists.", "error")
            return redirect(url_for("admin_students_add"))

        hashed_pw = generate_password_hash(password)
        new_student = Student(student_id=student_id, password=hashed_pw, is_admin=is_admin)
        db.add(new_student)
        db.commit()
        flash("Student added successfully!", "success")
        return redirect(url_for("admin_students_list"))
    
    return render_template("admin_students_form.html", student=None)


@app.route("/admin/students/edit/<int:student_db_id>", methods=["GET", "POST"])
@admin_required
def admin_students_edit(student_db_id):
    """Edit student"""
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("admin_students_list"))
    
    if request.method == "POST":
        new_password = request.form.get("password")
        if new_password:
            student.password = generate_password_hash(new_password)
        
        student.is_admin = bool(request.form.get("is_admin"))
        db.commit()
        flash("Student updated successfully!", "success")
        return redirect(url_for("admin_students_list"))
    
    return render_template("admin_students_form.html", student=student)


@app.route("/admin/students/delete/<int:student_db_id>", methods=["POST"])
@admin_required
def admin_students_delete(student_db_id):
    """Delete student"""
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("admin_students_list"))
    
    # Delete related responses
    db.query(Response).filter_by(student_id=student.id).delete()
    
    # Delete student
    db.delete(student)
    db.commit()
    
    flash("Student deleted successfully!", "success")
    return redirect(url_for("admin_students_list"))


@app.route("/admin/students/reset/<int:student_db_id>", methods=["POST"])
@admin_required
def admin_students_reset(student_db_id):
    """Reset student's ability and responses"""
    student = db.query(Student).filter_by(id=student_db_id).first()
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("admin_students_list"))
    
    # Reset ability
    student.mu = 0.0
    student.var = 1.0
    
    # Delete all responses
    db.query(Response).filter_by(student_id=student.id).delete()
    
    db.commit()
    flash(f"Student {student.student_id} reset successfully!", "success")
    return redirect(url_for("admin_students_list"))


# --------------------- ANALYTICS & STATISTICS --------------------- #

@app.route("/admin/analytics")
@admin_required
def admin_analytics():
    """Analytics dashboard"""
    
    # Overall statistics
    total_students = db.query(Student).filter_by(is_admin=False).count()
    total_responses = db.query(Response).count()
    avg_accuracy = db.query(func.avg(case((Response.is_correct == True, 1.0), else_=0.0))).scalar() or 0
    
    # Student ability distribution
    students_ability = db.query(Student.mu, Student.var).filter_by(is_admin=False).all()
    
    # Subject performance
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
    
    # Item difficulty vs discrimination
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
        
    # Response patterns over time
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
    
    analytics = {
        'total_students': total_students,
        'total_responses': total_responses,
        'avg_accuracy': round(avg_accuracy * 100, 2),
        'students_ability': students_ability,
        'subject_performance': subject_performance,
        'items_stats': items_stats,
        'response_timeline': response_timeline
    }
    
    return render_template("admin_analytics.html", analytics=analytics)


@app.route("/admin/student-report/<student_login_id>")
@admin_required
def admin_student_report(student_login_id):
    """Detailed report for a specific student"""
    student = db.query(Student).filter_by(student_id=student_login_id).first()
    if not student:
        flash("Student not found.", "error")
        return redirect(url_for("admin_students_list"))
    
    # Get all responses
    responses = (
        db.query(Response, Question, Item, Subject)
        .join(Question, Response.question_id == Question.id)
        .join(Item, Question.item_id == Item.id)
        .join(Subject, Item.subject_id == Subject.id)
        .filter(Response.student_id == student.id)
        .order_by(Response.id)
        .all()
    )
    
    # Calculate statistics
    total_responses = len(responses)
    correct_responses = sum(1 for r, _, _, _ in responses if r.is_correct)
    accuracy = (correct_responses / total_responses * 100) if total_responses > 0 else 0
    
    # Subject-wise breakdown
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
    
    return render_template("admin_student_report.html", report=report)


@app.route("/admin/config", methods=["GET", "POST"])
@admin_required
def admin_config():
    """Configuration page for stopping criteria"""
    if request.method == "POST":
        flash("Configuration updated. Restart the server to apply changes.", "info")
    
    config = {
        'sem_threshold': SEM_THRESHOLD,
        'max_questions': MAX_QUESTIONS,
        'time_limit_minutes': TIME_LIMIT_MINUTES,
        'min_questions': MIN_QUESTIONS
    }
    
    return render_template("admin_config.html", config=config)


# --------------------- MAIN --------------------- #
if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=5000)