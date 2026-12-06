# Real Estate Management System

An academic web-development project for a real-estate/property-management website. The repository contains static HTML pages, image assets, PDF design/reference files, and a small set of PHP endpoints intended to connect parts of the site to a MySQL database.

## Repository contents

### Frontend
- `home.html` — home page
- `about.html` — about page
- `contact.html` — contact page
- Image assets used by the website

### PHP endpoints
- `db.php` — MySQL connection configuration
- `contact.php` — accepts contact-form submissions
- `dashboard.php` — reads a buyer profile and interested properties from session/database data
- `fetch_properties.php` — returns property records as JSON

## Technology

- HTML
- PHP
- MySQL / MySQLi
- CSS and image assets

## Local setup — preliminary

The repository does not currently include a database schema or SQL seed file. The following is therefore a preliminary setup outline, not a verified one-click installation.

1. Install a local PHP/MySQL environment such as XAMPP.
2. Clone or copy the repository into the web server's document root.
3. Create the MySQL database expected by the current connection file (`Register`).
4. Create the tables and columns referenced by the PHP endpoints. A complete schema is not yet included in this repository.
5. Review and configure the database connection in `db.php` for your local environment.
6. Start Apache and MySQL, then open the relevant HTML page through the local web server.

Do not expose database credentials in committed files. Use local configuration that is excluded by Git.

## Current implementation notes

This repository is an academic project and has not yet been validated as a complete, secure, production-ready application.

A code review identified issues that should be resolved before relying on the PHP/database functionality:

- The connection file defines `$con`, while several endpoints refer to `$conn`.
- The connection file calls the legacy `mysql_error()` function.
- Contact-form and dashboard queries interpolate values into SQL instead of using prepared statements.
- User-controlled output in the dashboard needs HTML escaping.
- Database schema, seed data, and automated tests are not currently included.

These are known follow-up items, not claims that the application has been fixed.

## Planned improvements

- Add a versioned SQL schema and safe sample seed data.
- Standardise the MySQLi connection and error handling.
- Replace interpolated SQL with prepared statements.
- Validate incoming form data and escape rendered output.
- Add authentication/session checks and appropriate access controls.
- Add setup instructions that can be followed and tested from a clean environment.
- Add manual or automated tests for the PHP endpoints.

## Project status

**Status:** Existing academic project under review and improvement.

The frontend and PHP files are present, but the database setup and backend security need further work before the application can be described as fully functional.
