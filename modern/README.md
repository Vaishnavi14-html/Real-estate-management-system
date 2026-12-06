# Real Estate Management System — Django REST API Edition

The `modern/` folder introduces a Python/Django backend edition alongside the original academic HTML/PHP website. It provides a property listing API, enquiry submission, buyer wishlists, and Django admin management.

> **Status: v0.1 backend foundation.** This is an API/backend implementation. The original static website has not yet been migrated to a React or Django-template frontend. Database migrations, API tests, and local setup are included. Authentication uses Django/DRF session or configured authentication; no public buyer registration UI is included.

## Technology

- Python 3.11+
- Django 5.1
- Django REST Framework
- SQLite for local development
- Django ORM and built-in admin

## Implemented API

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/api/health/` | Public | Health check |
| GET | `/api/properties/` | Public | List available properties |
| GET | `/api/properties/{id}/` | Public | Property detail |
| POST | `/api/contact/` | Public | Submit an enquiry |
| GET | `/api/wishlist/` | Authenticated | List buyer wishlist |
| POST | `/api/wishlist/` | Authenticated | Add property to wishlist |
| DELETE | `/api/wishlist/{id}/` | Authenticated | Remove wishlist item |
| PATCH | `/api/admin/contact/{id}/` | Django staff | Mark enquiry read/unread |

Property listing filters: `type`, `location`, `min_price`, and `max_price`.

## Local setup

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
- Property list: http://127.0.0.1:8000/api/properties/
- Django admin: http://127.0.0.1:8000/admin/

## Add sample property data

Use Django admin to create a property listing. Choose a property type and set its location, price, area, bedroom count, and listing status.

## Run tests

```bash
python manage.py test
```

## Data model

- **Property:** listing details, price, location, type, area, and availability status.
- **BuyerProfile:** buyer metadata linked to Django's user model.
- **Wishlist:** unique buyer/property saved listing relationship.
- **ContactMessage:** validated property enquiry submissions.

## Security and production considerations

- Buyer wishlist endpoints require authentication.
- Contact input is validated by DRF serializers.
- Django ORM parameterizes database queries.
- Contact moderation is restricted to Django staff users.
- The local default secret key is for development only.
- Before deployment, configure a strong secret, DEBUG=0, ALLOWED_HOSTS, HTTPS, secure cookies, email delivery, database backups, rate limiting, and a production database.
- The public contact endpoint needs production-grade abuse protection and privacy/retention policy before exposure.

## Roadmap

1. **Current:** Django models, REST API, admin, filters, contact enquiries, buyer wishlists, tests.
2. **Frontend:** migrate property pages into Django templates or a React client.
3. **Identity:** buyer registration/login, password reset, roles, and ownership controls.
4. **Business workflows:** property submission, agent review, appointment scheduling, and enquiry status lifecycle.
5. **Operations:** PostgreSQL, Docker, CI, API documentation, and deployment.

The original HTML/PHP implementation remains in the repository root for reference.
