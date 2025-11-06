# models.py
from sqlalchemy import (
    Column, Integer, String, Float, Boolean, Text, DateTime, ForeignKey, UniqueConstraint
)
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Subject(Base):
    __tablename__ = "subjects"
    id = Column(Integer, primary_key=True)
    code = Column(String(64), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    items = relationship("Item", back_populates="subject")


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True)
    no_butir_soal = Column(String(128), nullable=True)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=True)
    difficulty = Column(Float)
    discrimination = Column(Float)
    difficulty_cluster = Column(String(64))

    subject = relationship("Subject", back_populates="items")
    question = relationship("Question", back_populates="item", uselist=False)

    __table_args__ = (
        UniqueConstraint("subject_id", "no_butir_soal", name="uq_subject_butir"),
    )


class Question(Base):
    __tablename__ = "questions"
    id = Column(Integer, primary_key=True)
    item_id = Column(Integer, ForeignKey("items.id"), nullable=False)
    text = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    item = relationship("Item", back_populates="question")
    choices = relationship("Choice", back_populates="question", cascade="all, delete-orphan")


class Choice(Base):
    __tablename__ = "choices"
    id = Column(Integer, primary_key=True)
    question_id = Column(Integer, ForeignKey("questions.id"), nullable=False)
    code = Column(String(4), nullable=False)
    text = Column(Text)
    is_correct = Column(Boolean, default=False)
    question = relationship("Question", back_populates="choices")
    __table_args__ = (UniqueConstraint("question_id", "code", name="uq_question_choice"),)


class Student(Base):
    __tablename__ = "students"
    id = Column(Integer, primary_key=True)
    student_id = Column(String(50), unique=True, nullable=False)
    password = Column(String, nullable=False)
    is_admin = Column(Boolean, default=False)
    mu = Column(Float, default=0.0)
    # Default variance models initial uncertainty for new students to slow SEM convergence
    var = Column(Float, default=0.2)
    sessions = relationship("TestSession", back_populates="student")
    responses = relationship("Response", back_populates="student")


class TestSession(Base):
    __tablename__ = "test_sessions"
    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    subject_id = Column(Integer, ForeignKey("subjects.id"), nullable=False)
    started_at = Column(DateTime, default=datetime.utcnow)
    finished_at = Column(DateTime)
    is_completed = Column(Boolean, default=False)
    last_question_id = Column(Integer)
    total_score = Column(Float, default=0.0)
    student = relationship("Student", back_populates="sessions")
    subject = relationship("Subject")


class Response(Base):
    __tablename__ = "responses"
    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey("test_sessions.id"))
    student_id = Column(Integer, ForeignKey("students.id"))
    question_id = Column(Integer, ForeignKey("questions.id"))
    choice_code = Column(String(8))
    is_correct = Column(Boolean)
    start_time = Column(DateTime, nullable=True)
    end_time = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    response_time = Column(Float, nullable=True)  # seconds taken to answer
    entropy_reduction = Column(Float, nullable=True)  # measure of uncertainty reduction
    student = relationship("Student", back_populates="responses")
    question = relationship("Question")