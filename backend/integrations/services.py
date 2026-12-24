"""Account linking, solve verification and the combined rating."""

import math
import secrets
from datetime import timedelta

from django.db import IntegrityError, transaction
from django.utils import timezone

from learning.models import Lesson
from learning.services import LOCKED, bypasses_gating, lesson_state, record_external_solve

from .clients import NotSupported, PlatformError, get_client
from .models import CatalogProblem, ExternalProblem, LinkedAccount, Platform

VERIFY_WINDOW = timedelta(minutes=30)
CF_VERIFY_PROBLEM = "1A"
RC_VERIFY_PROBLEM = "A0001"  # "A+B" on robocontest.uz


class LinkError(Exception):
    """User-facing error (Uzbek message)."""


# ---------------------------------------------------------------------------
# Linking and ownership verification
# ---------------------------------------------------------------------------

def instructions(account: LinkedAccount) -> str:
    if account.platform == Platform.CODEFORCES:
        return (
            f"Codeforces'da {account.handle} akkauntingizdan 1A (Theatre Square) masalasiga ataylab kompilyatsiya "
            f"xatosi beradigan kod yuboring (masalan, bitta so'z), so'ng 30 daqiqa ichida \"Tasdiqlash\" tugmasini bosing."
        )
    if account.platform == Platform.LEETCODE:
        return (
            f"LeetCode profilingizdagi \"About me\" (Summary) maydoniga vaqtincha {account.verification_token} kodini "
            "yozing va saqlang, so'ng \"Tasdiqlash\" tugmasini bosing. Tasdiqlangandan keyin kodni o'chirib qo'yishingiz mumkin."
        )
    if account.platform == Platform.ROBOCONTEST:
        return (
            f"Robocontest'da {account.handle} akkauntingizdan {RC_VERIFY_PROBLEM} (A+B) masalasiga ataylab kompilyatsiya "
            f"xatosi beradigan kod yuboring (masalan, bitta so'z), so'ng 30 daqiqa ichida \"Tasdiqlash\" tugmasini bosing."
        )
    return "Bu platforma hozircha qo'llab-quvvatlanmaydi."


def start_link(user, platform: str, handle: str) -> LinkedAccount:
    handle = (handle or "").strip()
    if platform not in Platform.values:
        raise LinkError("Noma'lum platforma.")
    if not handle or len(handle) > 100 or any(c.isspace() for c in handle):
        raise LinkError("Foydalanuvchi nomi (handle) noto'g'ri.")
    client = get_client(platform)
    try:
        profile = client.profile(handle)
    except NotSupported as exc:
        raise LinkError(str(exc)) from exc
    except PlatformError as exc:
        raise LinkError(f"'{handle}' akkaunti topilmadi.") from exc
    taken = LinkedAccount.objects.filter(platform=platform, handle__iexact=profile.handle, status=LinkedAccount.Status.VERIFIED)
    if taken.exclude(user=user).exists():
        raise LinkError("Bu akkaunt boshqa foydalanuvchiga bog'langan.")
    account, _ = LinkedAccount.objects.update_or_create(
        user=user, platform=platform,
        defaults={
            "handle": profile.handle, "status": LinkedAccount.Status.PENDING, "verified_at": None,
            "verification_token": "algoset-" + secrets.token_hex(4),
            "verification_started_at": timezone.now(), "last_error": "",
        },
    )
    return account


def verify_link(account: LinkedAccount) -> bool:
    if account.is_verified:
        return True
    started = account.verification_started_at
    expired = started is not None and timezone.now() - started > VERIFY_WINDOW
    if started is None or (expired and account.platform in (Platform.CODEFORCES, Platform.ROBOCONTEST)):
        raise LinkError("Tasdiqlash muddati o'tdi. Akkauntni qayta bog'lang.")
    client = get_client(account.platform)
    if account.platform == Platform.CODEFORCES:
        ok = client.has_compile_error_since(account.handle, CF_VERIFY_PROBLEM, int(started.timestamp()) - 60)
    elif account.platform == Platform.LEETCODE:
        ok = account.verification_token in client.profile(account.handle).about
    elif account.platform == Platform.ROBOCONTEST:
        ok = client.has_compile_error_since(account.handle, RC_VERIFY_PROBLEM, int(started.timestamp()) - 60)
    else:
        raise LinkError("Bu platforma hozircha qo'llab-quvvatlanmaydi.")
    if not ok:
        return False
    try:
        with transaction.atomic():
            account.status = LinkedAccount.Status.VERIFIED
            account.verified_at = timezone.now()
            account.verification_token = ""
            account.save(update_fields=["status", "verified_at", "verification_token"])
    except IntegrityError as exc:
        raise LinkError("Bu akkaunt boshqa foydalanuvchiga bog'langan.") from exc
    return True


# ---------------------------------------------------------------------------
# Sync: profile numbers + accepted solutions of curated problems
# ---------------------------------------------------------------------------

def sync_account(account: LinkedAccount, full_history: bool = False) -> list:
    """Refresh rating info and record solves of curated external problems. Returns new Solve rows."""
    if not account.is_verified:
        return []
    client = get_client(account.platform)
    profile = client.profile(account.handle)
    account.rating = profile.rating
    account.max_rating = profile.max_rating
    account.rated_contests = profile.rated_contests
    account.solved_count = profile.solved_count
    accepted = client.accepted(account.handle, None if full_history else 1000)
    if account.platform in (Platform.CODEFORCES, Platform.ROBOCONTEST) and account.solved_count is None:
        account.solved_count = len({a.problem_id for a in accepted}) if full_history else None
    ids = {a.problem_id for a in accepted}
    # Partial syncs only see recent attempts, so keep what was already known.
    account.solved_ids = sorted(ids if full_history else ids.union(account.solved_ids or []))
    account.last_synced_at = timezone.now()
    account.last_error = ""
    account.save()

    new = []
    for ext in ExternalProblem.objects.filter(platform=account.platform, external_id__in=ids):
        solve = record_external_solve(account.user, ext)
        if solve:
            new.append(solve)
    return new


def can_access_external(user, ext: ExternalProblem) -> bool:
    if bypasses_gating(user):
        return True
    lessons = Lesson.objects.filter(lesson_problems__external_problem=ext, is_published=True).select_related("module__track")
    return any(lesson_state(user, l) != LOCKED for l in lessons) if lessons else True


def check_solve(user, ext: ExternalProblem) -> dict:
    """Called from the lesson page after solving on the platform."""
    account = LinkedAccount.objects.filter(user=user, platform=ext.platform, status=LinkedAccount.Status.VERIFIED).first()
    if account is None:
        raise LinkError(f"Avval {ext.get_platform_display()} akkauntingizni bog'lang va tasdiqlang.")
    client = get_client(ext.platform)
    solved = any(a.problem_id == ext.external_id for a in client.accepted(account.handle, 200))
    if not solved and ext.platform in (Platform.CODEFORCES, Platform.ROBOCONTEST):
        solved = any(a.problem_id == ext.external_id for a in client.accepted(account.handle))
    solve = record_external_solve(user, ext) if solved else None
    return {"solved": solved, "new": solve is not None, "points": solve.points if solve else 0}


# ---------------------------------------------------------------------------
# Combined rating
# ---------------------------------------------------------------------------

# LeetCode contest rating -> approximate Codeforces-equivalent (heuristic, piecewise linear).
LEETCODE_TO_CF = [(1200, 700), (1500, 1100), (1700, 1400), (1900, 1650), (2100, 1900), (2300, 2100),
                  (2500, 2300), (2800, 2600), (3200, 3000)]


def _interp(x: float, table) -> float:
    if x <= table[0][0]:
        return table[0][1]
    for (x0, y0), (x1, y1) in zip(table, table[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return table[-1][1] + (x - table[-1][0])


def cf_equivalent(platform: str, rating: int | None) -> float | None:
    if rating is None:
        return None
    if platform == Platform.CODEFORCES:
        return float(rating)
    if platform == Platform.LEETCODE:
        return _interp(rating, LEETCODE_TO_CF)
    return None


def combined_rating(accounts) -> dict:
    """Weighted average of CF-equivalent ratings; weight grows with the number of rated contests."""
    parts = []
    for acc in accounts:
        if not acc.is_verified or acc.rated_contests <= 0:
            continue
        eq = cf_equivalent(acc.platform, acc.rating)
        if eq is None:
            continue
        weight = math.log2(1 + acc.rated_contests)
        parts.append({"platform": acc.platform, "handle": acc.handle, "rating": acc.rating,
                      "cf_equivalent": round(eq), "contests": acc.rated_contests, "weight": round(weight, 3)})
    total_w = sum(p["weight"] for p in parts)
    combined = round(sum(p["cf_equivalent"] * p["weight"] for p in parts) / total_w) if total_w else None
    return {"combined": combined, "parts": parts}


# ---------------------------------------------------------------------------
# Problem catalog
# ---------------------------------------------------------------------------

CATALOG_PLATFORMS = (Platform.CODEFORCES, Platform.ROBOCONTEST)


def sync_catalog_for(platform: str) -> int:
    """Upsert every public problem of one platform. Returns how many the platform listed."""
    entries = {e.external_id: e for e in get_client(platform).catalog()}
    CatalogProblem.objects.bulk_create(
        [
            CatalogProblem(
                platform=platform, external_id=e.external_id[:100], title=e.title[:300], url=e.url,
                level=e.level, rating=e.rating, tags=e.tags or [], solved_count=e.solved_count,
            )
            for e in entries.values()
        ],
        batch_size=500, update_conflicts=True, unique_fields=["platform", "external_id"],
        update_fields=["title", "url", "level", "rating", "tags", "solved_count"],
    )
    return len(entries)
