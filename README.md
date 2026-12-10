# msg-django-auth-forms

A small Django login and signup component with a clean responsive interface. It uses Django's built-in authentication, server-side form validation, a password strength indicator, and a protected account page.

## Features

- Login and signup tabs in one screen
- Show / hide password buttons
- Live weak / fair / strong password hint (vanilla JavaScript)
- Unique email check and Django password validators
- General invalid-login message (does not reveal which field failed)
- Protected My Account page and POST logout
- Account profile visible in Django Admin
- SQLite for local development and environment-based database configuration
- WhiteNoise static files support for Render

## Run locally

Use Python 3.12.

```bash
python -m venv venv
# Windows:
venv\\Scripts\\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and set a new `SECRET_KEY`. Then run:

```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

Admin is available at http://127.0.0.1:8000/admin/

## Add the accounts app to another Django project

1. Copy the `accounts` folder into the other project.
2. Add `"accounts"` to `INSTALLED_APPS`.
3. Include the app URLs in the project's root `urls.py`:

   ```python
   path("", include("accounts.urls")),
   ```

4. Keep Django's auth, sessions, messages and staticfiles apps and their middleware enabled.
5. Keep the password validators from this project's settings (or use your project's preferred validators).
6. Run `python manage.py makemigrations accounts` and `python manage.py migrate`.
7. Add the static files configuration and make sure the app templates and static folders are included.

The app uses Django's default User model. If your project uses a custom user model, update the signup form fields to match it before using the app.

## Render deployment

Create a new Web Service from the public GitHub repository.

- Build command: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start command: `gunicorn config.wsgi:application`

Set these environment variables in Render:

- `SECRET_KEY`: a long random secret
- `DEBUG`: `False`
- `ALLOWED_HOSTS`: your-service-name.onrender.com
- `CSRF_TRUSTED_ORIGINS`: https://your-service-name.onrender.com

For persistent production data, attach a Render PostgreSQL database and set `DATABASE_URL` to its internal connection string. The default SQLite database is suitable for local development, but Render's free filesystem may be temporary between deploys/restarts.

The free web service can sleep when inactive, so its first request may take a little time to wake up.

## GitHub checklist

Create a public repository named `msg-django-auth-forms` and push this project. Do not commit `.env`, `venv/`, `__pycache__/`, or `db.sqlite3`.

## Live link

Add your deployed Render URL here after deployment: `https://your-service-name.onrender.com`
