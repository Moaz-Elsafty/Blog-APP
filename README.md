# Blog App

A Django-powered blog application with tagging, comments, RSS feeds, sitemaps, sharing posts via email, and full-text search (PostgreSQL).

## Features

- **Posts**
  - Draft / Published workflow
  - Clean post URLs by date + slug (e.g. `/blog/2026/3/17/my-post/`)
  - Markdown rendering for post bodies
  - “Similar posts” based on shared tags
- **Tags** (via `django-taggit`)
  - Filter posts by tag
  - Tag-specific RSS feed
- **Comments**
  - Add comments on published posts
  - Admin moderation via `active` flag
- **Sharing**
  - Share a post via email (SMTP)
- **Search**
  - PostgreSQL trigram similarity search over post titles
- **RSS feeds**
  - Latest posts RSS feed
  - RSS feed for posts under a specific tag
- **SEO**
  - `sitemap.xml` for posts + tags
- **UI**
  - Basic templates + sidebar widgets (total posts, latest posts, most commented)
  - Simple CSS included (`blog/static/css/blog.css`)
- **Admin**
  - Enhanced admin listing/search/filtering for posts and comments

---

## Tech Stack

- Python + Django (Django `5.0.14`)
- PostgreSQL (driver: `psycopg`)
- `django-taggit` for tagging
- `python-decouple` for environment variables
- `Markdown` for rendering post content

See `requirements.txt` for the full list.

---

## Project Structure

- `mysite/` – Django project config (settings, root urls, wsgi/asgi)
- `blog/` – Main blog app (models, views, urls, templates, static, feeds, sitemaps)
- `manage.py` – Django management entrypoint

---

## Getting Started (Local Development)

### 1) Clone the repository

```bash
git clone https://github.com/Moaz-Elsafty/Blog-APP.git
cd Blog-APP
```

### 2) Create and activate a virtual environment

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 3) Install dependencies

```bash
pip install -r requirements.txt
```

### 4) Create a PostgreSQL database

This project is configured to use PostgreSQL via environment variables.

Create a database (example):

```sql
CREATE DATABASE myblog;
```

### 5) Configure environment variables

The project uses `python-decouple` and expects the following environment variables (e.g. in a `.env` file in the repo root):

```env
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=5432

EMAIL_HOST_USER=your_gmail_address_or_smtp_user
EMAIL_HOST_PASSWORD=your_email_app_password_or_smtp_password
DEFAULT_FROM_EMAIL=your_gmail_address_or_from_address
```

Notes:
- Email is configured to use Gmail SMTP by default (`smtp.gmail.com`, TLS, port `587`).
- For Gmail, you may need an **App Password** (recommended) rather than your normal account password.

### 6) Run migrations

```bash
python manage.py migrate
```

### 7) Create a superuser (optional but recommended)

```bash
python manage.py createsuperuser
```

### 8) Run the development server

```bash
python manage.py runserver
```

Open:
- App: `http://127.0.0.1:8000/blog/`
- Admin: `http://127.0.0.1:8000/admin/`

---

## Main Routes

Root URL configuration (`mysite/urls.py`) mounts the blog under `/blog/` and provides a sitemap.

### Blog

- `GET /blog/` — list published posts (paginated: 3 per page)
- `GET /blog/tag/<tag_slug>/` — list posts filtered by tag
- `GET /blog/<year>/<month>/<day>/<post>/` — post detail page (published only)
- `GET|POST /blog/<post_id>/share/` — share a post via email
- `POST /blog/<post_id>/comment/` — add a comment to a post
- `GET /blog/search/` — search posts (trigram similarity)

### Feeds (RSS)

- `GET /blog/feed/` — latest posts RSS (top 5)
- `GET /blog/tag/<tag_slug>/feed/` — RSS for posts with the given tag

### Sitemap

- `GET /sitemap.xml` — includes:
  - published posts
  - all tags

---

## Models Overview

### `Post`
- `title`, `slug`, `author`, `body`
- `publish`, `created`, `updated`
- `status`: Draft (`DF`) or Published (`PB`)
- `tags`: TaggableManager (taggit)
- Includes `get_absolute_url()` used by templates and RSS.

### `Comment`
- Linked to a `Post`
- `name`, `email`, `body`
- `active` flag for moderation

---

## Notes / Tips

- Posts shown on the site come from the custom manager `Post.published`.
- The sidebar uses custom template tags:
  - total number of posts
  - latest posts
  - most commented posts
- Markdown rendering is enabled via a custom template filter (`markdown`).
