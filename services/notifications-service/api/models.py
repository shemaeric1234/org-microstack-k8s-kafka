"""Data models for the service.

Concept: Django models map Python classes to database tables.
"""
from django.db import models


class Placeholder(models.Model):
    """Example model to show the pattern of defining a table."""

    created_at = models.DateTimeField(auto_now_add=True)
    label = models.CharField(max_length=255)

    def __str__(self) -> str:
        return self.label
