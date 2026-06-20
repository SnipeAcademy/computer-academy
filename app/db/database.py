"""Database connection and session setup."""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker


# SQLite stores the database in an academy.db file in the project directory.
DATABASE_URL = "sqlite:///./academy.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# Each request receives its own database session.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


class Base(DeclarativeBase):
    """Base class inherited by every database model."""


def get_db() -> Generator[Session, None, None]:
    """Provide a database session and always close it after the request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
