from flask import Flask, render_template, request, redirect, url_for, session
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Student, Question, Response
from evaluate_db import get_next_question, record_answer, get_student_result

import os

# =========================================================
# APP INITIALIZATION
# =========================================================
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "supersecretkey")

# Database connection (PostgreSQL or SQLite fallback)
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///adaptive_test.db")
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(bind=engine)

# =========================================================
# ROUTES
# =========================================================

@app.route("/", methods=["GET"])
def index():
    """Homepage with student login."""
    return render_template("index.html")


@app.route("/start", methods=["POST"])
def start():
    """Start a new adaptive test session for a student."""
    db = SessionLocal()
    student_id = request.form["student_id"].strip()

    # Check if student already exists, else create
    student = db.query(Student).filter_by(student_id=student_id).first()
    if not student:
        student = Student(student_id=student_id)
        db.add(student)
        db.commit()

    session["student_id"] = student_id

    # Initialize first question using LinUCB or prior
    question = get_next_question(student_id)

    if not question:
        return render_template("result.html", message="No questions available.")

    return render_template(
        "test.html",
        student_id=student_id,
        question_text=question["text"],
        options=question["options"],
        question_id=question["id"],
        current_step=question["step"],
        total_steps=question["total"],
        sem=question["sem"],
        progress=question["progress"]
    )


@app.route("/answer", methods=["POST"])
def answer():
    """Process a student's answer and adaptively select next question."""
    student_id = session.get("student_id")
    if not student_id:
        return redirect(url_for("index"))

    answer_data = {
        "student_id": student_id,
        "question_id": request.form["question_id"],
        "answer": request.form["answer"]
    }

    # Record the response and update student model
    next_q = record_answer(answer_data)

    if next_q is None:
        # If SEM threshold reached or no more questions, show results
        result = get_student_result(student_id)
        return render_template("result.html", **result)

    # Render next adaptive question
    return render_template("test.html", **next_q)


@app.route("/result/<student_id>", methods=["GET"])
def result(student_id):
    """Display final results for a given student."""
    result = get_student_result(student_id)
    return render_template("result.html", **result)


# =========================================================
# ERROR HANDLERS
# =========================================================
@app.errorhandler(404)
def not_found(e):
    return render_template("error.html", message="Page not found."), 404

@app.errorhandler(500)
def internal_error(e):
    return render_template("error.html", message="Server error occurred."), 500


# =========================================================
# ENTRY POINT
# =========================================================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"Running Adaptive Testing System on http://localhost:{port}")
    app.run(host="0.0.0.0", port=port, debug=True)