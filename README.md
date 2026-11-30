# Personal Book Tracker

## Project Description

Personal Book Tracker is a Django web application that helps users manage their personal book collections. Users can register, log in, add books, update reading status, maintain notes, and track reading progress. The application uses PostgreSQL and supports local and Docker-based execution.

## Features

- User registration, login, and logout.
- Add, view, edit, and delete personal books.
- Reading statuses: Want to Read, Currently Reading, and Completed.
- Optional notes for books.
- Search by title or author and filter by reading status.
- Dashboard with book statistics.
- Book activity records using Django signals.
- User-specific dashboard caching.
- Authenticated JSON summary API.
- User-specific data access, form validation, and success/error messages.

## Technologies Used

- **Backend:** Python, Django, Django ORM
- **Frontend:** HTML, CSS, Bootstrap, JavaScript
- **Database:** PostgreSQL
- **Tools:** Git, Docker, Docker Compose, Ubuntu (WSL)

## Project Structure

```text
Personal_Book_Tracker/
├── books/
│   ├── migrations/
│   ├── templates/books/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── signals.py
│   ├── urls.py
│   └── views.py
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── templates/base.html
├── .dockerignore
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── manage.py
├── requirements.txt
└── README.md
```

Environment files (`.env` and `.env.docker`) are created locally and must not be committed to Git.

## Prerequisites

- Python 3.14
- PostgreSQL (for local setup)
- Git
- Docker Engine
- Docker Compose

## Getting the Project

Clone the GitHub repository:

```bash
git clone https://github.com/surekha-rangam-xor/Personal_Book_Tracker.git
cd Personal_Book_Tracker
```


If you already have the project folder on your computer, open that folder in your terminal or VS Code and continue with the setup instructions below.

## Local Setup and Installation

### 1. Create and activate a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root and provide your own values:

```env
SECRET_KEY=your_django_secret_key
DB_NAME=personal_book_tracker
DB_USER=booktracker_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Ensure the PostgreSQL database and user exist and that the credentials match. Do not commit the real `.env` file.

### 4. Apply migrations

```bash
python manage.py migrate
```

### 5. Create an admin user (optional)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Docker Setup

Create `.env.docker` in the project root with your own values:

```env
SECRET_KEY=your_django_secret_key
DB_NAME=personal_book_tracker
DB_USER=booktracker_user
DB_PASSWORD=your_database_password
DB_HOST=db
DB_PORT=5432
```

Do not commit this file.

### 1. Build and start containers

```bash
sudo docker compose --env-file .env.docker up -d --build
```

### 2. Apply database migrations

```bash
sudo docker compose --env-file .env.docker exec web python manage.py migrate
```

### 3. Create an admin user (optional)

```bash
sudo docker compose --env-file .env.docker exec web python manage.py createsuperuser
```

Open http://localhost:8001/ in your browser.

### 4. Stop containers

```bash
sudo docker compose --env-file .env.docker down
```

PostgreSQL data is stored in the `postgres_data` named volume. Stopping containers without removing the volume preserves database data. Avoid `docker compose down -v` unless you intend to delete the volume and its data.

The commands use `sudo`, matching the current Ubuntu Docker setup. On systems configured to run Docker without `sudo`, the prefix can be omitted.

## Application URLs

| URL | Purpose |
|---|---|
| `/` | Dashboard |
| `/register/` | User registration |
| `/login/` | User login |
| `/logout/` | User logout |
| `/add/` | Add a book |
| `/my-books/` | View personal books |
| `/edit/<book_id>/` | Edit a book |
| `/delete/<book_id>/` | Delete a book |
| `/admin/` | Django admin panel |
| `/api/summary/` | Book summary JSON API |

### JSON Summary API

`/api/summary/` returns the authenticated user's total book count, currently reading count, completed count, and Want to Read count. Authentication is required. The endpoint returns JSON.

## Database Models

### Book

| Field | Description |
|---|---|
| `user` | Owner of the book |
| `title` | Book title |
| `author` | Book author |
| `notes` | Optional notes |
| `status` | Reading status |
| `created_at` | Creation date and time |
| `updated_at` | Last update date and time |

### BookActivity

| Field | Description |
|---|---|
| `user` | User associated with the action |
| `book_title` | Title of the affected book |
| `action` | Created, updated, or deleted |
| `timestamp` | Activity date and time |

Django signals create activity records when a book is created, updated, or deleted.

- Recent Activity section on the dashboard showing book names, operations (Added, Updated, Deleted), dates, and times.
- Automatic book activity tracking using Django signals.

## Security and Data Protection

- Django authentication protects user accounts and restricted pages.
- Users can access only their own books.
- CSRF tokens protect POST forms.
- Book deletion uses POST requests.
- Book titles are validated before saving.
- Sensitive settings are stored in environment variables.
- `.env` and `.env.docker` are excluded through `.gitignore`.
- Docker build context excludes environment files through `.dockerignore`.

## Project Checks

```bash
python manage.py check
python manage.py showmigrations
git status
```

These commands check Django configuration, migration status, and Git working-tree status. They are not a full automated test suite.

## Git Usage

```bash
git init
git add .
git commit -m "Describe your changes"
git status
```

Git tracks project changes and maintains version history.

## Application Architecture

The application follows Django's Model-View-Template (MVT) architecture.

### Request Flow

1. The user interacts with the application in a browser.
2. The browser sends an HTTP request to Django.
3. Django URL patterns route the request to a view.
4. The view processes the request and uses Django ORM to access the database.
5. The model represents and manages application data.
6. The view passes data to a template.
7. The template generates HTML, which Django returns as an HTTP response.

### Main Components

- **Model:** Represents and manages application data.
- **View:** Handles requests and application logic.
- **Template:** Displays information to users.
- **URL configuration:** Maps URL patterns to views.
- **Django ORM:** Performs database operations through Python objects and query methods.

## Docker Hub Image
The Personal Book Tracker Docker image is published on Docker Hub.

- Image: surekharangam/personal-book-tracker:latest
- Pull the published image:
- sudo docker pull surekharangam/personal-book-tracker:latest
- To rebuild and publish an updated version of the image:
- sudo docker compose --env-file .env.docker build web
 
- sudo docker tag personal_book_tracker-web:latest surekharangam/personal-book-tracker:latest
 
- sudo docker login
 
- sudo docker push surekharangam/personal-book-tracker:latest
- The image is available on Docker Hub after the push completes successfully.
 
 

## Important Notes

- Never commit real secret keys, database passwords, or environment files.
- Django's development server is intended for development and testing, not production deployment.
- Keep database credentials and other secrets private.
