"""CRUD endpoints for courses."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app import schemas
from app.db import models
from app.db.database import get_db
from app.security import get_current_admin


router = APIRouter(
    prefix="/courses",
    tags=["Courses"],
    dependencies=[Depends(get_current_admin)],
)


@router.post("", response_model=schemas.CourseRead, status_code=status.HTTP_201_CREATED)
def create_course(course: schemas.CourseCreate, db: Session = Depends(get_db)):
    """Create a new course."""
    existing_course = db.scalar(
        select(models.Course).where(models.Course.name == course.name)
    )
    if existing_course is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this name already exists",
        )

    db_course = models.Course(**course.model_dump())
    db.add(db_course)
    db.commit()
    db.refresh(db_course)
    return db_course


@router.get("", response_model=list[schemas.CourseRead])
def list_courses(db: Session = Depends(get_db)):
    """Return every course."""
    return db.scalars(select(models.Course)).all()


@router.get("/{course_id}", response_model=schemas.CourseRead)
def get_course(course_id: int, db: Session = Depends(get_db)):
    """Return one course by ID."""
    course = db.get(models.Course, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.put("/{course_id}", response_model=schemas.CourseRead)
def update_course(
    course_id: int,
    course_data: schemas.CourseCreate,
    db: Session = Depends(get_db),
):
    """Replace all editable fields of a course."""
    course = db.get(models.Course, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    existing_course = db.scalar(
        select(models.Course).where(
            models.Course.name == course_data.name,
            models.Course.id != course_id,
        )
    )
    if existing_course is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A course with this name already exists",
        )

    for field, value in course_data.model_dump().items():
        setattr(course, field, value)

    db.commit()
    db.refresh(course)
    return course


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int, db: Session = Depends(get_db)) -> None:
    """Delete a course."""
    course = db.get(models.Course, course_id)
    if course is None:
        raise HTTPException(status_code=404, detail="Course not found")

    db.delete(course)
    db.commit()
