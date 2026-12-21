from celery import shared_task

from .services import send_contest_reminders


@shared_task
def send_contest_reminders_task() -> int:
    return send_contest_reminders()
