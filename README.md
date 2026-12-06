# Real Estate Management System

An academic real-estate website that is being modernized in stages. The repository preserves the original HTML/PHP project and adds a separate Python/Django REST API implementation.

## Project editions

### Original website (repository root)

- HTML5, CSS3, JavaScript and image assets
- PHP endpoints for contact submissions, property listing, and buyer dashboard
- MySQL/MySQLi was the intended database layer

The original PHP endpoints have known connection-variable inconsistencies and SQL injection risks. They are retained as historical project code and should not be exposed to the internet.

### Modern backend edition (`modern/`)

**Technologies:** Python 3.11+, Django 5.1+, Django REST Framework, SQLite, Django ORM.

Implemented features:
- Property listing and detail API
- Filters by property type, location, and price range
- Property enquiry submission with validation and request throttling
- Authenticated buyer wishlist endpoints
- Django admin for properties, buyer profiles, wishlists, and enquiries
- Initial database migration and automated API tests

The modern edition is a backend/API foundation. The original HTML pages are not yet connected to the Django API and have not been migrated to React or Django templates.

## Run the modern backend

```bash
cd modern
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

- API health: http://127.0.0.1:8000/api/health/
- Property listings: http://127.0.0.1:8000/api/properties/
- Django admin: http://127.0.0.1:8000/admin/

Run tests:

```bash
python manage.py test
```

## Repository structure

```text
*.html, *.php        Original academic website and legacy PHP endpoints
*.jpg, *.png, *.pdf  Existing visual assets and reference documents
modern/
  config/            Django settings, URLs, WSGI
  properties/        Models, serializers, API views, admin, tests
  requirements.txt   Python dependencies
  manage.py          Django management entry point
```

## Security notes

The legacy PHP endpoints contain known defects and SQL injection risks. The modern edition uses Django ORM and serializer validation; wishlist endpoints require authentication and contact moderation is staff-only. Before production deployment, configure a strong secret key, DEBUG=0, allowed hosts, HTTPS, secure cookies, a production database, backups, and privacy/retention controls.

## Roadmap

1. **Current:** Django property API, contact enquiries, buyer wishlists, admin, tests.
2. Connect the existing frontend or replace it with a React/Django-template UI.
3. Add buyer registration, login, password reset, and role-specific agent workflows.
4. Add property submission/review, appointment scheduling, and enquiry lifecycle.
5. Add PostgreSQL, Docker, CI, API schema documentation, and deployment.

**Project status:** Original academic HTML/PHP application preserved; modern Django backend foundation added. The two editions are not yet integrated.
