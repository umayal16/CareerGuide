from datetime import datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


def _normalize_items(value: str | list[str]) -> list[str]:
    if isinstance(value, str):
        return [item.strip() for item in value.split(",") if item.strip()]
    return [item.strip() for item in value if item and item.strip()]


class StudentBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    degree: str = Field(..., min_length=2, max_length=160)
    year_of_study: str = Field(..., min_length=1, max_length=80)
    current_skills: list[str] = Field(default_factory=list)
    interests: list[str] = Field(default_factory=list)
    target_career_role: str = Field(..., min_length=2, max_length=120)

    @field_validator("current_skills", "interests", mode="before")
    @classmethod
    def normalize_lists(cls, value: str | list[str]) -> list[str]:
        return _normalize_items(value)


class StudentCreate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class GenerateRoadmapRequest(BaseModel):
    student_id: int | None = None
    profile: StudentCreate | None = None


class SkillGapItem(BaseModel):
    skill: str
    current_level: int = Field(..., ge=0, le=100)
    target_level: int = Field(..., ge=0, le=100)
    priority: str
    reason: str


class LearningMilestone(BaseModel):
    phase: str
    duration: str
    title: str
    outcomes: list[str]
    resources: list[str]


class ProjectRecommendation(BaseModel):
    title: str
    difficulty: str
    description: str
    skills_practiced: list[str]
    portfolio_outcome: str


class CertificationRecommendation(BaseModel):
    name: str
    provider: str
    rationale: str
    priority: str


class PreparationPlan(BaseModel):
    focus: str
    actions: list[str]


class RoadmapContent(BaseModel):
    summary: str
    skill_gap_analysis: list[SkillGapItem]
    required_technical_skills: list[str]
    required_soft_skills: list[str]
    learning_timeline: list[LearningMilestone]
    project_recommendations: list[ProjectRecommendation]
    certification_recommendations: list[CertificationRecommendation]
    internship_preparation: list[PreparationPlan]
    interview_preparation_plan: list[PreparationPlan]
    missing_skills: list[str]


class SkillProgress(BaseModel):
    skill: str
    progress: int = Field(..., ge=0, le=100)


class RoadmapResponse(BaseModel):
    id: int
    student: StudentResponse
    career_role: str
    readiness_score: int = Field(..., ge=0, le=100)
    content: RoadmapContent
    progress: list[SkillProgress]
    created_at: datetime


class ProgressUpdate(BaseModel):
    student_id: int
    skill: str = Field(..., min_length=1, max_length=120)
    progress: int = Field(..., ge=0, le=100)


class HealthResponse(BaseModel):
    status: str
    database: str


class RawRoadmapPayload(BaseModel):
    """Validation boundary for LLM JSON before storage."""

    readiness_score: int = Field(..., ge=0, le=100)
    content: RoadmapContent

    @field_validator("content", mode="before")
    @classmethod
    def ensure_content_dict(cls, value: Any) -> Any:
        if not isinstance(value, dict):
            raise ValueError("Roadmap content must be a JSON object")
        return value
