"""URL routes for the service API.

Concept: URL patterns map HTTP paths to view functions.
"""
from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("info/", views.info, name="info"),
]
