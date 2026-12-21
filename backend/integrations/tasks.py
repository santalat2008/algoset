import logging
import time

from celery import shared_task

from .clients import NotSupported, PlatformError, PlatformUnavailable
from .models import LinkedAccount

logger = logging.getLogger(__name__)


@shared_task
def sync_linked_accounts(pause_seconds: float = 2.0) -> int:
    """Refresh every verified account (ratings + curated solves). Paced for the platforms' rate limits."""
    done = 0
    for acc in LinkedAccount.objects.filter(status=LinkedAccount.Status.VERIFIED).select_related("user"):
        from .services import sync_account

        try:
            sync_account(acc)
            done += 1
        except (PlatformError, PlatformUnavailable, NotSupported) as exc:
            LinkedAccount.objects.filter(id=acc.id).update(last_error=str(exc)[:300])
            logger.warning("Sync failed for %s: %s", acc, exc)
        time.sleep(pause_seconds)
    return done
