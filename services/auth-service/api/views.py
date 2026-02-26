"""HTTP handlers for authentication and service metadata.

Concepts:
- Views are just Python callables that return HttpResponse.
- We use JsonResponse for API-friendly responses.
- JWTs are stateless tokens used by the gateway to authorize requests.
"""
import json
import os
import jwt
from datetime import datetime, timedelta
from django.http import JsonResponse
from django.conf import settings

# JWT settings pulled from the environment so they're easy to change.
JWT_SECRET = os.getenv("JWT_SECRET", "dev-jwt-secret")
JWT_ISSUER = os.getenv("JWT_ISSUER", "org-microstack")
JWT_TTL_MINUTES = int(os.getenv("JWT_TTL_MINUTES", "60"))


def health(_request):
    """Simple health check used by Docker/Kubernetes."""
    return JsonResponse({"status": "ok", "service": settings.APP_NAME})


def info(_request):
    """Minimal info endpoint to confirm settings are wired correctly."""
    return JsonResponse(
        {
            "service": settings.APP_NAME,
            "kafka": settings.KAFKA_BROKERS,
        }
    )


def _read_json(request):
    """Safely parse JSON from the request body."""
    try:
        return json.loads(request.body.decode("utf-8") or "{}")
    except Exception:
        return {}


def login(request):
    """Issue a short-lived JWT for the provided username.

The gateway will attach this token to subsequent requests.
"""
    if request.method != "POST":
        return JsonResponse({"error": "method not allowed"}, status=405)

    payload = _read_json(request)
    username = request.POST.get("username") or payload.get("username") or "user"

    now = datetime.utcnow()
    token = jwt.encode(
        {
            "sub": username,  # subject: who the token represents
            "iss": JWT_ISSUER,  # issuer: who created the token
            "iat": int(now.timestamp()),  # issued at
            "exp": int((now + timedelta(minutes=JWT_TTL_MINUTES)).timestamp()),
        },
        JWT_SECRET,
        algorithm="HS256",
    )

    return JsonResponse({"token": token})


def verify(request):
    """Validate the JWT presented by the gateway.

The NGINX gateway calls this endpoint as an auth_request check.
"""
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return JsonResponse({"error": "missing token"}, status=401)

    token = auth_header.replace("Bearer ", "", 1).strip()
    try:
        decoded = jwt.decode(token, JWT_SECRET, algorithms=["HS256"], issuer=JWT_ISSUER)
        return JsonResponse({"valid": True, "sub": decoded.get("sub")})
    except Exception:
        return JsonResponse({"valid": False}, status=401)
