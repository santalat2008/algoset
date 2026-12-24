import logging
import time
from datetime import datetime, timezone as dt_timezone

from celery import shared_task

from .clients import NotSupported, PlatformError, PlatformUnavailable
from .clients import get_client
from .models import ExternalContest, LinkedAccount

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


CONTEST_PLATFORMS = ("codeforces", "leetcode")


@shared_task
def sync_upcoming_contests() -> int:
    """Upsert upcoming contests from every platform that exposes them. One failing platform does not stop the rest."""
    total = 0
    for platform in CONTEST_PLATFORMS:
        try:
            contests = get_client(platform).upcoming_contests()
        except (PlatformError, PlatformUnavailable, NotSupported) as exc:
            logger.warning("Contest sync failed for %s: %s", platform, exc)
            continue
        for c in contests:
            ExternalContest.objects.update_or_create(
                platform=platform, external_id=c.external_id,
                defaults={"name": c.name[:300], "url": c.url, "duration_seconds": c.duration_seconds,
                          "start_time": datetime.fromtimestamp(c.start_time, tz=dt_timezone.utc)},
            )
            total += 1
    return total


@shared_task
def sync_catalog() -> dict:
    """Daily: pull new problems from every platform with a public list. One failure does not stop the rest."""
    from .services import CATALOG_PLATFORMS, sync_catalog_for

    result = {}
    for platform in CATALOG_PLATFORMS:
        try:
            result[str(platform)] = sync_catalog_for(platform)
        except (PlatformError, PlatformUnavailable, NotSupported) as exc:
            logger.warning("Catalog sync failed for %s: %s", platform, exc)
            result[str(platform)] = None
    return result
