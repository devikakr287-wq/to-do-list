# TaskFlow - Django To-Do List Web App

TaskFlow is a beginner-friendly Django project with login/signup/logout, task management, reminders, a 7-day calendar, dashboard stats, personal settings, dark/light mode, search, filters, and a responsive glassmorphism UI.

## Features

- User authentication with Django auth
- Add, edit, delete, and complete tasks
- Priority levels, due dates, and reminder times
- Browser reminder notifications
- 7-day weekly calendar
- Dashboard statistics for total, pending, completed, and overdue tasks
- Personal settings for birthdays, anniversaries, favorite people, and hobbies
- Search and filters by status and priority
- Responsive mobile layout
- Separate Django templates, static CSS, and JavaScript
- SQLite database through Django ORM

## Project Structure

```text
todo_project/
  settings.py
  urls.py
  wsgi.py
tasks/
  migrations/
  static/
    css/style.css
    js/main.js
  templates/
    base.html
    dashboard.html
    settings.html
    registration/
    tasks/
  admin.py
  apps.py
  forms.py
  models.py
  urls.py
  views.py
manage.py
requirements.txt
```

## Setup

1. Create and activate a virtual environment.

```bash
python -m venv venv
venv\Scripts\activate
```

On macOS/Linux:

```bash
python -m venv venv
source venv/bin/activate
```

2. Install dependencies.

```bash
pip install -r requirements.txt
```

3. Apply database migrations.

```bash
python manage.py migrate
```

4. Run the development server.

```bash
python manage.py runserver
```

5. Open the app.

```text
http://127.0.0.1:8000/
```

## Optional Admin User

Create a superuser if you want to manage tasks and personal data from the Django admin.

```bash
python manage.py createsuperuser
```

Admin URL:

```text
http://127.0.0.1:8000/admin/
```

## Customization Tips

- Change colors in `tasks/static/css/style.css` under the `:root` variables.
- Edit task fields in `tasks/models.py`, then run `python manage.py makemigrations` and `python manage.py migrate`.
- Update dashboard cards in `tasks/templates/dashboard.html`.
- Adjust reminder polling in `tasks/static/js/main.js`.

## Notes

Browser notifications require permission from the user. In development, notifications work on `localhost` or `127.0.0.1`.
