# Shree Digital Academy API

A small teaching application for learning FastAPI through student, course, and enrollment management.

## Tech stack

- Python 3.11+
- FastAPI and Uvicorn
- SQLAlchemy 2.0 typed declarative models
- Pydantic v2
- SQLite

## Project structure

```text
app/
  __init__.py
  main.py
  schemas.py
  db/
    __init__.py
    database.py
    models.py
  routers/
    __init__.py
    students.py
    courses.py
    enrollments.py
README.md
requirements.txt
```

## Setup

Install [uv](https://docs.astral.sh/uv/) if it is not already available, then create a virtual environment:

```bash
uv venv
```

Activate it on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows, activate it with:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
uv pip install -r requirements.txt
```

## Run the application

```bash
uv run uvicorn app.main:app --reload
```

Open Swagger UI at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs). ReDoc is available at [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc).

## Endpoint summary

### Students

- `POST /students` - create a student
- `GET /students` - list all students
- `GET /students/{student_id}` - get one student
- `PUT /students/{student_id}` - update a student
- `DELETE /students/{student_id}` - delete a student

### Courses

- `POST /courses` - create a course
- `GET /courses` - list all courses
- `GET /courses/{course_id}` - get one course
- `PUT /courses/{course_id}` - update a course
- `DELETE /courses/{course_id}` - delete a course

### Enrollments

- `POST /enrollments` - enroll a student in a course
- `GET /enrollments` - list enrollments, optionally filtered by `student_id` or `course_id`
- `GET /enrollments/{enrollment_id}` - get one enrollment
- `DELETE /enrollments/{enrollment_id}` - un-enroll a student

Tables are created automatically when the app starts. Switching from SQLite to PostgreSQL is a one-line change to `DATABASE_URL` in `app/db/database.py`.
