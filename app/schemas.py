"""Pydantic schemas describe the API request and response data."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.db.models import CourseCategory


class Token(BaseModel):
    """Bearer token returned after a successful login."""

    access_token: str
    token_type: str = "bearer"


class StudentCreate(BaseModel):
    """Data needed to create or fully update a student."""

    name: str
    dob: date
    mobile: str
    email: EmailStr | None = None
    address: str | None = None
    bio: str | None = None


class StudentRead(StudentCreate):
    """Student data returned by the API."""

    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class CourseCreate(BaseModel):
    """Data needed to create or fully update a course."""

    name: str
    category: CourseCategory
    fee: float
    duration_months: int
    description: str | None = None


class CourseRead(CourseCreate):
    """Course data returned by the API."""

    id: int

    model_config = ConfigDict(from_attributes=True)


class EnrollmentCreate(BaseModel):
    """Data needed to enroll a student in a course."""

    student_id: int
    course_id: int
    enrolled_fee: float
    discount_applied: float
    expected_course_end_date: date
    enrolled_date: date = Field(default_factory=date.today)


class EnrollmentRead(EnrollmentCreate):
    """Enrollment data returned by the API."""

    id: int

    model_config = ConfigDict(from_attributes=True)
