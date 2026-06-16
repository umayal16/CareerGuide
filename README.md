# Smart Career Roadmap Generator

Students enter their current skills, interests, education level, and target career role. The system generates a personalized career roadmap with skill gap analysis, learning milestones, projects, certifications, internship preparation, interview preparation, and an interactive dashboard.

## Tech Stack

- **Frontend:** React, TypeScript, Tailwind CSS, Recharts, Vite
- **Backend:** FastAPI, SQLAlchemy, Pydantic
- **Database:** SQLite
- **AI:** OpenAI API or any OpenAI-compatible chat-completions provider

The backend includes a deterministic fallback generator, so the app works without an API key for demos and local development.

## Core Features

- Student profile form for name, degree, year of study, current skills, interests, and target role
- AI-powered roadmap generation for:
  - Data Scientist
  - Software Engineer
  - AI Engineer
  - Data Analyst
  - Cybersecurity Analyst
  - Product Manager
- Dashboard with readiness score, skill progress charts, timeline, and missing-skill highlights
- SQLite storage for student profiles, generated roadmaps, and progress tracking
- Responsive, professional career-focused UI

## Folder Structure

```text
.
├── backend
│   ├── app
│   │   ├── ai_service.py          # Prompt construction, LLM call, fallback generation
│   │   ├── database.py            # SQLite engine/session setup
│   │   ├── main.py                # FastAPI app and routes
│   │   ├── models.py              # SQLAlchemy tables
│   │   ├── roadmap_templates.py   # Role-specific skill/project/cert templates
│   │   └── schemas.py             # Pydantic request/response models
│   ├── sample_data
│   │   └── students.json
│   ├── .env.example
│   ├── requirements.txt
│   └── seed.py
├── frontend
│   ├── src
│   │   ├── components
│   │   │   ├── Dashboard.tsx
│   │   │   ├── ProfileForm.tsx
│   │   │   ├── RoadmapDetails.tsx
│   │   │   └── RoadmapTimeline.tsx
│   │   ├── lib
│   │   │   └── api.ts
│   │   ├── App.tsx
│   │   ├── index.css
│   │   ├── main.tsx
│   │   └── types.ts
│   ├── .env.example
│   ├── index.html
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
└── README.md
```

## Installation

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

The backend runs on `http://localhost:8000`.

### 2. Optional AI Configuration

Edit `backend/.env`:

```env
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=
LLM_MODEL=gpt-4o-mini
```

For OpenAI-compatible providers, set `OPENAI_BASE_URL` and `LLM_MODEL` to the provider values. If `OPENAI_API_KEY` is empty, the backend uses the built-in role templates.

### 3. Seed Sample Data

```bash
cd backend
source .venv/bin/activate
python seed.py
```

Sample profiles are defined in `backend/sample_data/students.json`.

### 4. Frontend

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

The frontend runs on `http://localhost:5173`.

## API Endpoints

### `POST /student`

Creates a student profile.

```json
{
  "name": "Aarav Mehta",
  "degree": "B.Tech Computer Science",
  "year_of_study": "3rd Year",
  "current_skills": ["Python", "SQL", "Git"],
  "interests": ["Healthcare AI", "Data Visualization"],
  "target_career_role": "Data Scientist"
}
```

### `GET /students`

Returns saved student profiles.

### `POST /generate-roadmap`

Generates and stores a roadmap. You can pass a new profile:

```json
{
  "profile": {
    "name": "Maya Iyer",
    "degree": "B.E. Information Technology",
    "year_of_study": "2nd Year",
    "current_skills": ["JavaScript", "React", "Git"],
    "interests": ["Web Platforms", "Cloud"],
    "target_career_role": "Software Engineer"
  }
}
```

Or generate for an existing student:

```json
{
  "student_id": 1
}
```

### `GET /roadmap/{id}`

Returns a stored roadmap by ID.

### `POST /progress`

Updates progress for a tracked skill.

```json
{
  "student_id": 1,
  "skill": "Python",
  "progress": 75
}
```

## AI Prompt Logic

`backend/app/ai_service.py` builds a structured prompt using:

- Student profile fields
- Supported role benchmark templates
- Required JSON schema
- Instructions for skill gaps, timeline phases, projects, certifications, internships, and interviews

LLM responses are validated with Pydantic before storage. Invalid or unavailable AI responses fall back to deterministic role-specific templates from `backend/app/roadmap_templates.py`.

## Development Notes

- SQLite database file is created at `backend/data/career_roadmap.db`.
- Frontend API base URL is configured with `VITE_API_BASE_URL`.
- FastAPI interactive docs are available at `http://localhost:8000/docs`.
- The UI can be used immediately with the prefilled sample profile in the form.
