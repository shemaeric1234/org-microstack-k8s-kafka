#!/usr/bin/env python
"""Django's command-line utility for administrative tasks.

Key concept: Django management commands are invoked via this entrypoint.
Examples: `python manage.py migrate`, `python manage.py runserver`.
"""
import os
import sys


def main() -> None:
    """Run administrative tasks."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "app.settings")
    try:
        # Import inside the function so Django initializes correctly.
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and available on your PYTHONPATH environment variable?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
