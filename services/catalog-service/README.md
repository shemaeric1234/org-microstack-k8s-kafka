# Service Overview

This service is a minimal Django API for the microservices learning stack.

## Key Concepts
- **Django app**: The `api` app contains the URLs and views.
- **Views**: Functions in `api/views.py` that return JSON responses.
- **URLs**: Routes defined in `api/urls.py` map paths to views.
- **Settings**: `app/settings.py` wires up the database and service config.

## Files to Start With
- `manage.py`: Django command runner (`migrate`, `runserver`)
- `app/settings.py`: environment-driven config
- `api/views.py`: main service endpoints

## Endpoints (via gateway)
- `GET /api/<service>/health/`
- `GET /api/<service>/info/`
