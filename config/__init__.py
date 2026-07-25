# Ensures the Celery app is loaded whenever Django starts, so shared_task
# decorators registered anywhere in the project always find an app instance.
from .celery import app as celery_app

__all__ = ("celery_app",)
