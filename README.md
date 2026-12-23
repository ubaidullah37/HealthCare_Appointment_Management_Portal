# HealthCare Appointment Management Portal

A Django-based web portal for managing healthcare appointments, built as a university project.

## Features

- Appointment booking and management through a dedicated `appointments` app
- Server-rendered pages with Django templates and static assets
- SQLite database for local development
- Report generation scripts for project documentation

## Project Structure

```
HealthCarePortal/
├── HealthCarePortal/   # Django project settings and URLs
├── appointments/       # Appointment management app
├── templates/          # HTML templates
├── static/             # CSS and static assets
└── manage.py           # Django management entry point
```

## Run Locally

1. Install Django:
   ```bash
   pip install django
   ```
2. Apply migrations:
   ```bash
   cd HealthCarePortal
   python manage.py migrate
   ```
3. Start the development server:
   ```bash
   python manage.py runserver
   ```
4. Open http://127.0.0.1:8000/ in your browser.
