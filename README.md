# Job Application Tracker — Backend

Django REST API for tracking job applications through Applied → Interviewing → Offer/Rejected.

## Stack
Django, Django REST Framework, PostgreSQL (Render) / SQLite (local dev), django-cors-headers, whitenoise, gunicorn.

## Local setup

```bash
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional, for /admin/
python manage.py runserver
```

API runs at `http://127.0.0.1:8000`. Endpoints:

- `GET/POST /api/applications/`
- `GET/PATCH/DELETE /api/applications/{id}/`
- `GET /health/`
- `/admin/` — Django admin, view/edit entries directly

## Environment variables

Copy `.env.example` to `.env` for local reference (Django doesn't auto-load `.env` —
set these in your shell or your host's dashboard):

- `SECRET_KEY` — long random string, required in production
- `DEBUG` — `True` locally, `False` in production
- `ALLOWED_HOSTS` — comma-separated, e.g. `your-app.onrender.com`
- `DATABASE_URL` — Postgres connection string (Render provides this)
- `CORS_ALLOWED_ORIGINS` — your frontend's URL, e.g. `https://your-tracker.vercel.app`

## Deploy to Render

1. Push this repo to GitHub.
2. On render.com: New → Web Service → connect the repo.
3. Build command: `pip install -r requirements.txt && python manage.py migrate`
4. Start command: `gunicorn config.wsgi --log-file -`
5. Add a Postgres database (New → PostgreSQL), copy its Internal Database URL into this
   service's `DATABASE_URL` env var.
6. Set `SECRET_KEY`, `ALLOWED_HOSTS` (your Render URL), and `CORS_ALLOWED_ORIGINS`
   (your Vercel frontend URL) in the Environment tab.
7. Deploy.
