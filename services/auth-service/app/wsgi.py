"""WSGI config for the service.

Concept: WSGI is a Python standard for web servers to communicate with Django.
"""
import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
application = get_wsgi_application()
