"""HTTP handlers for the service.

Concepts:
- Views are simple Python functions that return responses.
- JsonResponse is a Django helper for JSON APIs.
"""
from django.http import JsonResponse
from django.conf import settings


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
