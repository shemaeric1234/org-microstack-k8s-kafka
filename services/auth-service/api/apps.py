"""Application configuration for the api app.

Concept: Each Django app has a config class for metadata and defaults.
"""
from django.apps import AppConfig


class ApiConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "api"
