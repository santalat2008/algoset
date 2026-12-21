"""Submission processing pipeline."""

import logging

from django.db import transaction

from core.models import Submission

logger = logging.getLogger(__name__)


def process_submission(submission_id: int) -> None:
    """Grade one submission and apply its side effects. Safe to retry."""
    from core.services import apply_submission_result

    from .grading import judge_submission

    with transaction.atomic():
        sub = Submission.objects.select_for_update().select_related("problem", "user", "contest").filter(id=submission_id).first()
        if sub is None or sub.is_final:
            return
        sub.status = Submission.Status.RUNNING
        sub.save(update_fields=["status"])

    judge_submission(sub)
    apply_submission_result(sub)


def enqueue_submission(submission_id: int) -> None:
    process_submission(submission_id)
