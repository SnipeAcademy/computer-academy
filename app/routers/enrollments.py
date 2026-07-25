"""Endpoints for enrolling and un-enrolling students."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import schemas
from app.db import models
from app.db.database import get_db
from app.security import get_current_admin


router = APIRouter(
    prefix="/enrollments",
    tags=["Enrollments"],
    dependencies=[Depends(get_current_admin)],
)


@router.post("", response_model=schemas.EnrollmentRead, status_code=status.HTTP_201_CREATED)
def create_enrollment(
    enrollment: schemas.EnrollmentCreate,
    db: Session = Depends(get_db),
):
    """Enroll a student after checking the student, course, and duplicate."""
    student = db.get(models.Student, enrollment.student_id)
    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    course = db.get(models.Course, enrollment.course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    existing_enrollment = db.scalar(
        select(models.Enrollment).where(
            models.Enrollment.student_id == enrollment.student_id,
            models.Enrollment.course_id == enrollment.course_id,
        )
    )
    if existing_enrollment is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Student is already enrolled in this course",
        )

    db_enrollment = models.Enrollment(**enrollment.model_dump())
    db.add(db_enrollment)
    db.commit()
    db.refresh(db_enrollment)
    return db_enrollment


@router.get("", response_model=list[schemas.EnrollmentRead])
def list_enrollments(
    student_id: int | None = None,
    course_id: int | None = None,
    db: Session = Depends(get_db),
):
    """Return enrollments, optionally filtered by student or course."""
    query = select(models.Enrollment)

    if student_id is not None:
        query = query.where(models.Enrollment.student_id == student_id)
    if course_id is not None:
        query = query.where(models.Enrollment.course_id == course_id)

    return db.scalars(query).all()


@router.get("/{enrollment_id}", response_model=schemas.EnrollmentRead)
def get_enrollment(enrollment_id: int, db: Session = Depends(get_db)):
    """Return one enrollment by ID."""
    enrollment = db.get(models.Enrollment, enrollment_id)
    if enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    return enrollment


@router.delete("/{enrollment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_enrollment(enrollment_id: int, db: Session = Depends(get_db)) -> None:
    """Un-enroll a student by deleting an enrollment."""
    enrollment = db.get(models.Enrollment, enrollment_id)
    if enrollment is None:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    db.delete(enrollment)
    db.commit()
