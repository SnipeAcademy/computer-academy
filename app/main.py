"""Application entry point for Shree Digital Academy."""

from fastapi import FastAPI

from app.db import models  # Import models so SQLAlchemy knows about every table.
from app.db.database import Base, engine
from app.routers import auth, courses, enrollments, students


app = FastAPI(
    title="Shree Digital Academy API",
    description=(
        "A teaching API for Shree Digital Academy. "
        "Try the interactive documentation at /docs."
    ),
)


@app.on_event("startup")
def create_database_tables() -> None:
    """Create missing tables when the application starts."""
    # A real project would use database migrations instead of create_all.
    Base.metadata.create_all(bind=engine)


# Add each resource's endpoints to the application.
app.include_router(auth.router)
app.include_router(students.router)
app.include_router(courses.router)
app.include_router(enrollments.router)


@app.get("/")
def read_root() -> dict[str, str]:
    """Welcome visitors and point them to the interactive API docs."""
    return {
        "message": "Welcome to the Shree Digital Academy API",
        "docs": "/docs",
    }
