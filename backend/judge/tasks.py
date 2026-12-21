"""Submission processing pipeline (Celery tasks).

With a broker configured (REDIS_URL) submissions are graded by the Celery
worker. Without one (local dev, tests) Celery runs tasks eagerly, i.e. in the
calling process, which still executes code only inside Judge0.
"""

import logging
from datetime import timedelta

from celery import shared_task
from django.conf import settings
from django.db import transaction
from django.utils import timezone

from core.models import Submission

from .executors import TransientExecutorError

logger = logging.getLogger(__name__)

MAX_RETRIES = 3


def locked_submission_query(submission_id: int):
    """Submission row locked for grading. contest is a nullable FK (LEFT OUTER JOIN),
    and PostgreSQL refuses FOR UPDATE on the nullable side of an outer join, so lock
    only the submission row itself (SQLite, used by the tests, ignores FOR UPDATE)."""
    return (
        Submission.objects.select_for_update(of=("self",))
        .select_related("problem", "user", "contest")
        .filter(id=submission_id)
    )


def process_submission(submission_id: int, raise_transient: bool = False) -> None:
    """Grade one submission and apply its side effects. Safe to call twice."""
    from core.services import apply_submission_result

    from .grading import judge_submission

    with transaction.atomic():
        sub = locked_submission_query(submission_id).first()
        if sub is None or sub.is_final:
            return
        sub.status = Submission.Status.RUNNING
        sub.save(update_fields=["status"])

    try:
        judge_submission(sub, raise_transient=raise_transient)
    except TransientExecutorError:
        Submission.objects.filter(id=sub.id).update(status=Submission.Status.PENDING)
        raise
    apply_submission_result(sub)


@shared_task(bind=True, max_retries=MAX_RETRIES, acks_late=True)
def judge_submission_task(self, submission_id: int) -> None:
    last_try = self.request.retries >= MAX_RETRIES
    try:
        process_submission(submission_id, raise_transient=not last_try)
    except TransientExecutorError as exc:
        raise self.retry(exc=exc, countdown=5 * (self.request.retries + 1))


@shared_task
def requeue_stale_submissions(minutes: int = 5) -> int:
    """Re-enqueue submissions stuck in Pending/Running (worker crash, lost message)."""
    cutoff = timezone.now() - timedelta(minutes=minutes)
    ids = list(
        Submission.objects.filter(
            status__in=[Submission.Status.PENDING, Submission.Status.RUNNING], created_at__lt=cutoff
        ).values_list("id", flat=True)[:200]
    )
    Submission.objects.filter(id__in=ids, status=Submission.Status.RUNNING).update(status=Submission.Status.PENDING)
    for sid in ids:
        judge_submission_task.delay(sid)
    return len(ids)


def enqueue_submission(submission_id: int) -> None:
    if getattr(settings, "CELERY_TASK_ALWAYS_EAGER", False):
        process_submission(submission_id)
        return
    transaction.on_commit(lambda: judge_submission_task.delay(submission_id))
