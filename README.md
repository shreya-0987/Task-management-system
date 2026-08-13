# Task Management Application

## Project Overview
This is a simple, full-stack Task Management web application built with Django and Django REST Framework. It allows users to register, log in, and manage personal tasks with create, read, update, and delete (CRUD) operations. Each user can only see and manage their own tasks. The app uses SQLite for storage and provides a REST API for task operations.

## Features
- User registration, login, and logout (Django auth)
- Authentication and authorization (session-based)
- Create, view, update, delete tasks
- Mark tasks as Pending or Completed
- Task priority: Low, Medium, High
- Task due date, description, created_at, updated_at
- REST API endpoints for task CRUD (owner-only access)
- Responsive, professional dashboard (HTML/CSS/vanilla JS)

## Technologies Used
- Python 3.10+ (tested with Python 3.14)
- Django
- Django REST Framework
- SQLite (default Django DB)
- HTML, CSS, Vanilla JavaScript

## Project Structure
Top-level files and folders (important ones):

- manage.py
- requirements.txt
- taskmanager/ (Django project)
  - settings.py
  - urls.py
- tasks/ (Django app)
  - models.py
  - views.py
  - forms.py
  - serializers.py
  - api.py
  - urls.py
- templates/tasks/ (HTML templates)
- static/ (CSS and JS assets)
- scripts/create_superuser.py (non-interactive superuser creator)
- tests/smoke_test.py, tests/final_test.py (verification scripts)

## Installation / Setup
1. Clone or copy the project into your workspace.
2. Create and activate a virtual environment (Windows):

```powershell
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Apply migrations:

```powershell
python manage.py migrate
```

## How to run the Django server

```powershell
python manage.py runserver
# Open http://127.0.0.1:8000/ in your browser
```

## User Registration and Login
- Register: Visit `/register/` and create a new account.
- Login: Visit `/login/`.
- After logging in you are redirected to the dashboard (`/`) where you can manage tasks.

## Task CRUD Functionality
- Create: Use the form on the dashboard to add a task (title, description, priority, due date, status).
- View: Your tasks are listed on the dashboard; only your tasks are shown.
- Update: Click "Edit" on a task to update its fields.
- Delete: Click "Delete" and confirm to remove a task.
- Toggle status: Use the "Toggle" action to switch between Pending and Completed.

## REST API Endpoints
- `GET /api/tasks/` — List tasks for authenticated user
- `POST /api/tasks/` — Create a task (auth required)
- `GET /api/tasks/{id}/` — Retrieve a specific task (owner only)
- `PUT/PATCH /api/tasks/{id}/` — Update a task (owner only)
- `DELETE /api/tasks/{id}/` — Delete a task (owner only)

Authentication: Session-based (login via UI; use session cookies for API requests).

## Authentication and Authorization
- Uses Django's built-in authentication system.
- API uses Django REST Framework's `SessionAuthentication` and a custom permission class to ensure only the task owner can access or modify a task.

## Database
- Default: SQLite database at `db.sqlite3` in project root.
- No extra configuration required for local development.

## Creating a Superuser
- Non-interactive script (already provided):

```powershell
python scripts/create_superuser.py
```

- Or use Django's interactive command:

```powershell
python manage.py createsuperuser
```

Default script creates a user `admin` with password `AdminPass123!` (you may change or delete this after first run).

## Accessing Django Admin
- Open http://127.0.0.1:8000/admin/ and log in with a superuser account.

## Testing Instructions
- Quick smoke test (automated):

```powershell
python tests\smoke_test.py
```

- Final verification script:

```powershell
python tests\final_test.py
```

These scripts use Django's test client to exercise registration/login, task CRUD, API access, and ownership rules. They print status codes and short summaries.

## Notes for Submission
- The app is intentionally simple and suitable for a college project.
- All logic enforcing ownership resides server-side (views and API permission classes).
- The UI uses vanilla HTML/CSS/JS and is responsive for mobile and desktop.

If you want, I can add a short assignment report or demo checklist tailored for submission. 
