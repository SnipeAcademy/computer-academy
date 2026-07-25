"""CRUD endpoints for students."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import schemas
from app.db import models
from app.db.database import get_db
from app.security import get_current_admin


router = APIRouter(
    prefix="/students",
    tags=["Students"],
    dependencies=[Depends(get_current_admin)],
)


@router.post("", response_model=schemas.StudentRead, status_code=status.HTTP_201_CREATED)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    """Create a new student."""
    if student.email is not None:
        existing_student = db.scalar(
            select(models.Student).where(models.Student.email == student.email)
        )
        if existing_student is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A student with this email already exists",
            )

    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


@router.get("", response_model=list[schemas.StudentRead])
def list_students(db: Session = Depends(get_db)):
    """Return every student."""
    return db.scalars(select(models.Student)).all()


@router.get("/{student_id}", response_model=schemas.StudentRead)
def get_student(student_id: int, db: Session = Depends(get_db)):
    """Return one student by ID."""
    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


@router.put("/{student_id}", response_model=schemas.StudentRead)
def update_student(
    student_id: int,
    student_data: schemas.StudentCreate,
    db: Session = Depends(get_db),
):
    """Replace all editable fields of a student."""
    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    if student_data.email is not None:
        existing_student = db.scalar(
            select(models.Student).where(
                models.Student.email == student_data.email,
                models.Student.id != student_id,
            )
        )
        if existing_student is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A student with this email already exists",
            )

    for field, value in student_data.model_dump().items():
        setattr(student, field, value)

    db.commit()
    db.refresh(student)
    return student


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a student."""
    student = db.get(models.Student, student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()
