from sqlalchemy import Column, Integer, String, Float, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# =========================================================
# STUDENT MODEL
# =========================================================
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(18), unique=True, nullable=False)  # e.g. NIM/NIP
    mu = Column(Float, default=0.5)    # current ability estimate
    var = Column(Float, default=1.0)   # ability variance
    responses = relationship("Response", back_populates="student")

# =========================================================
# QUESTION MODEL
# =========================================================
class Question(Base):
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, autoincrement=True)
    text = Column(String, nullable=False)
    opt_a = Column(String, nullable=False)
    opt_b = Column(String, nullable=False)
    opt_c = Column(String, nullable=False)
    opt_d = Column(String, nullable=False)
    correct_opt = Column(String, nullable=False)
    difficulty = Column(Float, nullable=False)
    discrimination = Column(Float, nullable=False)

    responses = relationship("Response", back_populates="question")

# =========================================================
# RESPONSE MODEL
# =========================================================
class Response(Base):
    __tablename__ = "responses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    student_id = Column(String(18), ForeignKey("students.student_id"), nullable=False)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    chosen_option = Column(String, nullable=False)
    correct = Column(Boolean, default=False)

    student = relationship("Student", back_populates="responses")
    question = relationship("Question", back_populates="responses")