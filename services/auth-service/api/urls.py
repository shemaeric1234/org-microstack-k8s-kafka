"""URL routes for the auth service.

Concept: URL patterns map HTTP paths to view functions.
"""
from django.urls import path
from . import views

urlpatterns = [
    path("health/", views.health, name="health"),
    path("info/", views.info, name="info"),
    path("auth/login/", views.login, name="login"),
    path("auth/verify/", views.verify, name="verify"),
]
