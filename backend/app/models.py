from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    degree: Mapped[str] = mapped_column(String(160), nullable=False)
    year_of_study: Mapped[str] = mapped_column(String(80), nullable=False)
    current_skills_json: Mapped[str] = mapped_column(Text, nullable=False, default="[]")
    interests_json: Mapped[str] = mapped_column(Text, nullable=False, default="[]")
    target_career_role: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    roadmaps: Mapped[list["Roadmap"]] = relationship(
        "Roadmap",
        back_populates="student",
        cascade="all, delete-orphan",
    )
    progress_items: Mapped[list["Progress"]] = relationship(
        "Progress",
        back_populates="student",
        cascade="all, delete-orphan",
    )


class Roadmap(Base):
    __tablename__ = "roadmaps"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), nullable=False, index=True)
    career_role: Mapped[str] = mapped_column(String(120), nullable=False, index=True)
    readiness_score: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    payload_json: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    student: Mapped[Student] = relationship("Student", back_populates="roadmaps")


class Progress(Base):
    __tablename__ = "progress"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    student_id: Mapped[int] = mapped_column(ForeignKey("students.id"), nullable=False, index=True)
    skill: Mapped[str] = mapped_column(String(120), nullable=False)
    progress: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )

    student: Mapped[Student] = relationship("Student", back_populates="progress_items")
