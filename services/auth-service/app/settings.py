"""Django settings for the auth service.

Inline notes explain core Django concepts used throughout the project.
"""
import os
from pathlib import Path

# BASE_DIR is the root of this Django service (used for paths).
BASE_DIR = Path(__file__).resolve().parent.parent

# SECRET_KEY is required by Django for cryptographic signing.
# In production, always set this via an environment variable or secret manager.
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-secret-key")

# DEBUG toggles verbose error pages and other dev-only behavior.
DEBUG = os.getenv("DJANGO_DEBUG", "false").lower() == "true"

# ALLOWED_HOSTS restricts which host headers Django will accept.
# Using "*" is ok for learning, but tighten this in production.
ALLOWED_HOSTS = ["*"]

# INSTALLED_APPS defines which Django apps are loaded.
# Apps are pluggable modules that can include models, views, and migrations.
INSTALLED_APPS = [
    "django.contrib.contenttypes",  # Core model/content framework.
    "corsheaders",  # Handles CORS for browser-based frontend calls.
    "django.contrib.auth",  # Built-in authentication system.
    "django.contrib.sessions",  # Session framework.
    "django.contrib.messages",  # One-off messages framework.
    "django.contrib.staticfiles",  # Static asset handling.
    "api",  # Local app for service endpoints.
]

# MIDDLEWARE is a stack of request/response processors.
# Order matters: each middleware can mutate the request or response.
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",  # CSRF protection for cookie-based auth.
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# ROOT_URLCONF points to the module that defines URL patterns.
ROOT_URLCONF = "app.urls"

# TEMPLATES config is required even if you only build APIs.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    }
]

# WSGI_APPLICATION is the entrypoint for WSGI servers (gunicorn, uWSGI).
WSGI_APPLICATION = "app.wsgi.application"

# DATABASES uses environment variables for the per-service Postgres instance.
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("POSTGRES_DB", "app_db"),
        "USER": os.getenv("POSTGRES_USER", "app_user"),
        "PASSWORD": os.getenv("POSTGRES_PASSWORD", "app_password"),
        "HOST": os.getenv("POSTGRES_HOST", "localhost"),
        "PORT": os.getenv("POSTGRES_PORT", "5432"),
    }
}

# Localization settings.
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# STATIC_URL defines the base URL for static files (CSS, JS, images).
STATIC_URL = "/static/"

# DEFAULT_AUTO_FIELD controls the primary key field type for models.
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Custom service settings.
APP_NAME = os.getenv("APP_NAME", "service")

# Kafka broker list used by services that publish/consume events.
# In this project, it's a string like "kafka:9092".
KAFKA_BROKERS = os.getenv("KAFKA_BROKERS", "kafka:9092")

# CORS_ALLOW_ALL_ORIGINS is a dev-only convenience.
CORS_ALLOW_ALL_ORIGINS = True
