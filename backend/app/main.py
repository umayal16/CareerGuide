from __future__ import annotations

import json
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from .ai_service import generate_roadmap
from .database import Base, engine, get_db
from .models import Progress, Roadmap, Student
from .schemas import (
    GenerateRoadmapRequest,
    HealthResponse,
    ProgressUpdate,
    RawRoadmapPayload,
    RoadmapResponse,
    SkillProgress,
    StudentCreate,
    StudentResponse,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Career Roadmap Generator API",
    description="AI-powered career roadmap generation for students.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DbSession = Annotated[Session, Depends(get_db)]


def _encode_list(items: list[str]) -> str:
    return json.dumps(items)


def _decode_list(value: str) -> list[str]:
    try:
        decoded = json.loads(value)
        return decoded if isinstance(decoded, list) else []
    except json.JSONDecodeError:
        return []


def _student_to_response(student: Student) -> StudentResponse:
    return StudentResponse(
        id=student.id,
        name=student.name,
        degree=student.degree,
        year_of_study=student.year_of_study,
        current_skills=_decode_list(student.current_skills_json),
        interests=_decode_list(student.interests_json),
        target_career_role=student.target_career_role,
        created_at=student.created_at,
    )


def _create_student(db: Session, payload: StudentCreate) -> Student:
    student = Student(
        name=payload.name,
        degree=payload.degree,
        year_of_study=payload.year_of_study,
        current_skills_json=_encode_list(payload.current_skills),
        interests_json=_encode_list(payload.interests),
        target_career_role=payload.target_career_role,
    )
    db.add(student)
    db.commit()
    db.refresh(student)
    return student


def _student_to_create(student: Student) -> StudentCreate:
    response = _student_to_response(student)
    return StudentCreate(
        name=response.name,
        degree=response.degree,
        year_of_study=response.year_of_study,
        current_skills=response.current_skills,
        interests=response.interests,
        target_career_role=response.target_career_role,
    )


def _sync_progress_from_roadmap(db: Session, student_id: int, payload: RawRoadmapPayload) -> None:
    existing = {
        item.skill.lower(): item
        for item in db.scalars(select(Progress).where(Progress.student_id == student_id)).all()
    }
    for gap in payload.content.skill_gap_analysis:
        key = gap.skill.lower()
        if key in existing:
            existing[key].progress = gap.current_level
        else:
            db.add(Progress(student_id=student_id, skill=gap.skill, progress=gap.current_level))
    db.commit()


def _roadmap_to_response(db: Session, roadmap: Roadmap) -> RoadmapResponse:
    payload = RawRoadmapPayload.model_validate_json(roadmap.payload_json)
    progress_rows = db.scalars(select(Progress).where(Progress.student_id == roadmap.student_id)).all()
    return RoadmapResponse(
        id=roadmap.id,
        student=_student_to_response(roadmap.student),
        career_role=roadmap.career_role,
        readiness_score=roadmap.readiness_score,
        content=payload.content,
        progress=[SkillProgress(skill=item.skill, progress=item.progress) for item in progress_rows],
        created_at=roadmap.created_at,
    )


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", database="sqlite")


@app.post("/student", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, db: DbSession) -> StudentResponse:
    student = _create_student(db, payload)
    return _student_to_response(student)


@app.get("/students", response_model=list[StudentResponse])
def list_students(db: DbSession) -> list[StudentResponse]:
    students = db.scalars(select(Student).order_by(Student.created_at.desc())).all()
    return [_student_to_response(student) for student in students]


@app.post("/generate-roadmap", response_model=RoadmapResponse, status_code=status.HTTP_201_CREATED)
def create_roadmap(payload: GenerateRoadmapRequest, db: DbSession) -> RoadmapResponse:
    if payload.student_id is None and payload.profile is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Provide either student_id or profile.",
        )

    if payload.student_id is not None:
        student = db.get(Student, payload.student_id)
        if student is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found.")
        profile = _student_to_create(student)
    else:
        student = _create_student(db, payload.profile)  # type: ignore[arg-type]
        profile = payload.profile

    roadmap_payload = generate_roadmap(profile)
    roadmap = Roadmap(
        student_id=student.id,
        career_role=profile.target_career_role,
        readiness_score=roadmap_payload.readiness_score,
        payload_json=roadmap_payload.model_dump_json(),
    )
    db.add(roadmap)
    db.commit()
    db.refresh(roadmap)
    _sync_progress_from_roadmap(db, student.id, roadmap_payload)
    db.refresh(roadmap)
    return _roadmap_to_response(db, roadmap)


@app.get("/roadmap/{roadmap_id}", response_model=RoadmapResponse)
def get_roadmap(roadmap_id: int, db: DbSession) -> RoadmapResponse:
    roadmap = db.get(Roadmap, roadmap_id)
    if roadmap is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Roadmap not found.")
    return _roadmap_to_response(db, roadmap)


@app.post("/progress", response_model=SkillProgress)
def update_progress(payload: ProgressUpdate, db: DbSession) -> SkillProgress:
    student = db.get(Student, payload.student_id)
    if student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found.")

    progress = db.scalar(
        select(Progress).where(
            Progress.student_id == payload.student_id,
            Progress.skill == payload.skill,
        )
    )
    if progress is None:
        progress = Progress(
            student_id=payload.student_id,
            skill=payload.skill,
            progress=payload.progress,
        )
        db.add(progress)
    else:
        progress.progress = payload.progress
    db.commit()
    db.refresh(progress)
    return SkillProgress(skill=progress.skill, progress=progress.progress)
