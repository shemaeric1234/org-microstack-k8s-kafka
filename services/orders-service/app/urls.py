"""Root URL configuration for the service.

Django concept: URL patterns map paths to view functions.
We keep all routes inside the api app for clarity.
"""
from django.urls import include, path

urlpatterns = [
    path("", include("api.urls")),
]
