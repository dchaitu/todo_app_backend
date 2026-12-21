# todo_app_backend

A Django REST Framework backend for a task-list app, with JWT authentication and Google sign-in.

## Features

- Custom `User` model with a profile picture
- Register, log in and log out; JWT access and refresh tokens with `djangorestframework-simplejwt`, plus a token-verify endpoint
- Google sign-in (OAuth code exchange) with reCAPTCHA checking, using `django-allauth` and `dj-rest-auth`
- Tasks with an id, title, label, status (backlog, todo, in progress, done, canceled) and priority (low, medium, high), linked to a user
- `tasks.json` sample data that can be bulk-loaded with `import_json_data()` in `app/utils.py`
- CORS set up for a frontend running on `http://localhost:3000`

## API

| Method | Path | Description |
| --- | --- | --- |
| POST | `/register/` | Create a user |
| POST | `/login/` | Log in and get tokens |
| GET | `/logout/` | Log out |
| GET | `/tasks/` | List the logged-in user's tasks |
| GET | `/tasks/<user_id>/` | List tasks for a user |
| POST | `/add/` | Add a task |
| GET | `/users/` | List users |
| POST | `/token-verify/` | Check a JWT |
| POST | `/rest-auth/google/` | Sign in with Google |
| POST | `/set-username/` | Set a username after Google sign-in |

## Tech stack

Python, Django 4.2, Django REST Framework, SimpleJWT, django-allauth, dj-rest-auth, django-cors-headers, SQLite

## How to run

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations app
python manage.py migrate
python manage.py runserver
```

Google sign-in and reCAPTCHA need your own Google OAuth client and reCAPTCHA keys in the settings.

## Status

Learning project: backend for a task-list frontend.
