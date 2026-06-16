from __future__ import annotations

import json
from pathlib import Path

from app.database import Base, SessionLocal, engine
from app.main import _create_student
from app.schemas import StudentCreate

SAMPLE_FILE = Path(__file__).resolve().parent / "sample_data" / "students.json"


def main() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        students = json.loads(SAMPLE_FILE.read_text())
        for student_payload in students:
            _create_student(db, StudentCreate.model_validate(student_payload))
        print(f"Seeded {len(students)} student profiles.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
