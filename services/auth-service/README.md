# Auth Service Overview

This service issues and verifies JWTs for the gateway.

## Key Concepts
- **JWT**: Stateless token that proves identity to the gateway.
- **Issuer/Expiry**: Set in `api/views.py` when creating tokens.
- **Verify endpoint**: Used by NGINX `auth_request` to validate tokens.

## Files to Start With
- `manage.py`: Django command runner
- `app/settings.py`: JWT/Kafka settings
- `api/views.py`: login and verify endpoints

## Endpoints (via gateway)
- `POST /auth/login/` – returns a JWT
- `GET /auth/verify/` – validates JWT (internal to gateway)
- `GET /api/auth/health/` – health check (if routed)
- `GET /api/auth/info/` – service info (if routed)
