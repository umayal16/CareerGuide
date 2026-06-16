from __future__ import annotations

import json
from typing import Any

from pydantic import ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict

from .roadmap_templates import SUPPORTED_ROLES, get_role_template
from .schemas import RawRoadmapPayload, StudentCreate


class Settings(BaseSettings):
    openai_api_key: str | None = None
    openai_base_url: str | None = None
    llm_model: str = "gpt-4o-mini"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


def _normalize(value: str) -> str:
    return value.strip().lower()


def _matches(skill: str, current_skills: list[str]) -> bool:
    normalized_skill = _normalize(skill)
    return any(normalized_skill in _normalize(existing) or _normalize(existing) in normalized_skill for existing in current_skills)


def build_roadmap_prompt(profile: StudentCreate) -> str:
    role_template = get_role_template(profile.target_career_role)
    return f"""
You are a senior career mentor and technical hiring advisor for university students.
Generate a personalized, realistic career roadmap for the student's target role.

Student profile:
- Name: {profile.name}
- Degree: {profile.degree}
- Year of study: {profile.year_of_study}
- Current skills: {", ".join(profile.current_skills) or "Not specified"}
- Interests: {", ".join(profile.interests) or "Not specified"}
- Target career role: {profile.target_career_role}

Supported benchmark roles: {", ".join(SUPPORTED_ROLES)}
Benchmark technical skills for this role: {", ".join(role_template.technical_skills)}
Benchmark soft skills for this role: {", ".join(role_template.soft_skills)}

Return only valid JSON using this exact schema:
{{
  "readiness_score": 0-100 integer,
  "content": {{
    "summary": "2-3 sentence personalized overview",
    "skill_gap_analysis": [
      {{
        "skill": "skill name",
        "current_level": 0-100 integer,
        "target_level": 0-100 integer,
        "priority": "High|Medium|Low",
        "reason": "why this matters for the target role"
      }}
    ],
    "required_technical_skills": ["skill"],
    "required_soft_skills": ["skill"],
    "learning_timeline": [
      {{
        "phase": "Month 1-2",
        "duration": "2 months",
        "title": "milestone title",
        "outcomes": ["observable outcome"],
        "resources": ["resource type or course suggestion"]
      }}
    ],
    "project_recommendations": [
      {{
        "title": "project name",
        "difficulty": "Beginner|Intermediate|Advanced",
        "description": "project description",
        "skills_practiced": ["skill"],
        "portfolio_outcome": "what the student can show recruiters"
      }}
    ],
    "certification_recommendations": [
      {{
        "name": "certification",
        "provider": "provider",
        "rationale": "why it is useful",
        "priority": "High|Medium|Low"
      }}
    ],
    "internship_preparation": [
      {{
        "focus": "preparation area",
        "actions": ["specific action"]
      }}
    ],
    "interview_preparation_plan": [
      {{
        "focus": "interview topic",
        "actions": ["specific practice action"]
      }}
    ],
    "missing_skills": ["skill"]
  }}
}}

Make the roadmap practical for the student's year of study. Include 5-8 skill gaps,
4 timeline phases, 2-3 portfolio projects, 2-3 certifications, and targeted placement guidance.
""".strip()


def _fallback_payload(profile: StudentCreate) -> RawRoadmapPayload:
    template = get_role_template(profile.target_career_role)
    current_skills = profile.current_skills
    gap_items: list[dict[str, Any]] = []

    for skill in template.technical_skills[:8]:
        has_skill = _matches(skill, current_skills)
        current_level = 68 if has_skill else 25
        priority = "Medium" if has_skill else "High"
        gap_items.append(
            {
                "skill": skill,
                "current_level": current_level,
                "target_level": 85,
                "priority": priority,
                "reason": (
                    f"{skill} is already part of {profile.name}'s foundation and should be strengthened "
                    f"with role-specific practice."
                    if has_skill
                    else f"{skill} is a core capability recruiters expect for {profile.target_career_role} roles."
                ),
            }
        )

    known_required = sum(1 for skill in template.technical_skills if _matches(skill, current_skills))
    readiness_score = max(25, min(92, round(35 + (known_required / len(template.technical_skills)) * 45 + min(len(profile.interests), 4) * 3)))
    missing_skills = [item["skill"] for item in gap_items if item["current_level"] < item["target_level"]][:6]

    timeline = [
        {
            "phase": "Month 1-2",
            "duration": "2 months",
            "title": "Build the role foundation",
            "outcomes": [
                f"Refresh fundamentals for {profile.target_career_role}.",
                "Complete structured notes and weekly practice checkpoints.",
            ],
            "resources": [
                "Official documentation and beginner-to-intermediate course modules",
                "Role-specific roadmap videos and practice labs",
            ],
        },
        {
            "phase": "Month 3-4",
            "duration": "2 months",
            "title": "Convert skills into portfolio evidence",
            "outcomes": [
                f"Ship one guided project connected to {', '.join(profile.interests[:2]) or 'the target domain'}.",
                "Publish a clean README with problem statement, architecture, and learnings.",
            ],
            "resources": [
                "GitHub project boards",
                "Kaggle, freeCodeCamp, TryHackMe, or product teardown libraries depending on role",
            ],
        },
        {
            "phase": "Month 5-6",
            "duration": "2 months",
            "title": "Practice industry workflows",
            "outcomes": [
                "Complete a capstone project with testing, metrics, or evaluation.",
                "Request feedback from peers, mentors, or online communities.",
            ],
            "resources": [
                "Mock sprint planning templates",
                "Open-source issue trackers and role-specific case libraries",
            ],
        },
        {
            "phase": "Month 7-8",
            "duration": "2 months",
            "title": "Placement and interview readiness",
            "outcomes": [
                "Prepare a targeted resume and project walkthrough stories.",
                "Run weekly mock interviews and track weak areas.",
            ],
            "resources": [
                "STAR story bank",
                "LeetCode, StrataScratch, PM case banks, or SOC labs based on role",
            ],
        },
    ]

    projects = [
        {
            "title": title,
            "difficulty": "Intermediate" if index == 0 else "Advanced",
            "description": description,
            "skills_practiced": skills,
            "portfolio_outcome": "A recruiter-ready GitHub repository with screenshots, decisions, and measurable results.",
        }
        for index, (title, description, skills) in enumerate(template.projects)
    ]

    certifications = [
        {
            "name": name,
            "provider": provider,
            "rationale": f"Signals structured learning aligned with {profile.target_career_role} expectations.",
            "priority": "High" if index == 0 else "Medium",
        }
        for index, (name, provider) in enumerate(template.certifications)
    ]

    payload = {
        "readiness_score": readiness_score,
        "content": {
            "summary": (
                f"{profile.name} is targeting {profile.target_career_role} from a {profile.degree} background. "
                "This roadmap prioritizes high-signal skills, portfolio proof, and placement preparation tailored "
                f"to the student's current skills in {', '.join(current_skills) or 'foundational coursework'}."
            ),
            "skill_gap_analysis": gap_items,
            "required_technical_skills": template.technical_skills,
            "required_soft_skills": template.soft_skills,
            "learning_timeline": timeline,
            "project_recommendations": projects,
            "certification_recommendations": certifications,
            "internship_preparation": [
                {
                    "focus": "Resume and portfolio targeting",
                    "actions": [
                        "Create one-page resume bullets that quantify project impact.",
                        f"Tailor keywords around {profile.target_career_role} responsibilities.",
                        "Add GitHub, LinkedIn, and portfolio links with consistent project narratives.",
                    ],
                },
                {
                    "focus": "Application strategy",
                    "actions": [
                        "Track 8-10 weekly applications with role, referral status, and follow-up date.",
                        "Prepare a 30-second pitch connecting degree, interests, and target role.",
                        "Ask alumni or seniors for role-specific feedback before interviews.",
                    ],
                },
            ],
            "interview_preparation_plan": [
                {
                    "focus": topic.title(),
                    "actions": [
                        f"Practice {topic} questions twice per week.",
                        "Write post-practice notes with mistakes, corrections, and next drills.",
                    ],
                }
                for topic in template.interview_topics
            ],
            "missing_skills": missing_skills,
        },
    }
    return RawRoadmapPayload.model_validate(payload)


def _extract_json(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.strip("`")
        if cleaned.lower().startswith("json"):
            cleaned = cleaned[4:].strip()
    return json.loads(cleaned)


def generate_roadmap(profile: StudentCreate) -> RawRoadmapPayload:
    settings = Settings()
    if not settings.openai_api_key:
        return _fallback_payload(profile)

    try:
        from openai import OpenAI

        client = OpenAI(api_key=settings.openai_api_key, base_url=settings.openai_base_url)
        response = client.chat.completions.create(
            model=settings.llm_model,
            messages=[
                {
                    "role": "system",
                    "content": "You generate strict JSON career roadmaps for students. Never include markdown.",
                },
                {"role": "user", "content": build_roadmap_prompt(profile)},
            ],
            response_format={"type": "json_object"},
            temperature=0.4,
        )
        content = response.choices[0].message.content or "{}"
        return RawRoadmapPayload.model_validate(_extract_json(content))
    except (ImportError, json.JSONDecodeError, ValidationError, Exception):
        return _fallback_payload(profile)
