import logging
import secrets
from datetime import timedelta
from zoneinfo import ZoneInfo

from django.conf import settings
from django.db import IntegrityError, transaction
from django.utils import timezone

from integrations.models import ExternalContest

from .models import NotificationLog, NotificationPreference
from .telegram import TelegramError, get_notifier

logger = logging.getLogger(__name__)


def preference_for(user) -> NotificationPreference:
    pref, _ = NotificationPreference.objects.get_or_create(user=user)
    return pref


_bot_username_cache = {}


def bot_username() -> str:
    """TELEGRAM_BOT_USERNAME, or the username getMe reports for the configured token (cached)."""
    configured = getattr(settings, "TELEGRAM_BOT_USERNAME", "").lstrip("@")
    if configured:
        return configured
    notifier = get_notifier()
    if notifier is None:
        return ""
    key = getattr(notifier, "token", id(notifier))
    if key not in _bot_username_cache:
        try:
            _bot_username_cache[key] = notifier.get_me().get("username", "")
        except TelegramError as exc:
            logger.warning("Telegram getMe failed: %s", exc)
            return ""
    return _bot_username_cache[key]


HELP_TEXT = (
    "Algo Set boti musobaqalar haqida eslatib turadi.\n"
    "/upcoming — yaqin musobaqalar ro'yxati\n"
    "/stop — eslatmalarni o'chirish\n"
    "Ulash uchun saytdagi profil sahifasida \"Telegram'ni ulash\" tugmasini bosing."
)


def upcoming_text(limit: int = 5, now=None) -> str:
    now = now or timezone.now()
    contests = ExternalContest.objects.filter(start_time__gt=now).order_by("start_time")[:limit]
    if not contests:
        return "Hozircha rejalashtirilgan musobaqalar yo'q."
    tz = ZoneInfo(settings.TIME_ZONE)
    lines = ["Yaqin musobaqalar (Toshkent vaqti):"]
    for c in contests:
        lines.append(f"• {c.get_platform_display()}: {c.name} — {c.start_time.astimezone(tz):%d.%m %H:%M}")
    return "\n".join(lines)


def telegram_link(user) -> dict:
    """Create a one-time /start code; the user opens t.me/<bot>?start=<code>."""
    pref = preference_for(user)
    pref.telegram_link_code = secrets.token_urlsafe(16)
    pref.save(update_fields=["telegram_link_code"])
    bot = bot_username()
    return {"code": pref.telegram_link_code, "url": f"https://t.me/{bot}?start={pref.telegram_link_code}" if bot else None}


def handle_update(update: dict) -> str | None:
    """One update from Telegram (webhook or polling): /start [code], /stop, /upcoming, /help."""
    msg = update.get("message") or {}
    text = (msg.get("text") or "").strip()
    chat_id = str((msg.get("chat") or {}).get("id", ""))
    if not chat_id or not text.startswith("/"):
        return None
    notifier = get_notifier()
    reply = None
    if text.startswith("/start"):
        parts = text.split(maxsplit=1)
        code = parts[1] if len(parts) > 1 else ""
        pref = NotificationPreference.objects.filter(telegram_link_code=code).first() if code else None
        if pref is None:
            reply = "Salom! " + HELP_TEXT
        else:
            NotificationPreference.objects.filter(telegram_chat_id=chat_id).exclude(id=pref.id).update(telegram_chat_id="")
            pref.telegram_chat_id = chat_id
            pref.telegram_link_code = ""
            pref.telegram_linked_at = timezone.now()
            pref.save()
            reply = f"Tayyor! {pref.user.username}, endi musobaqalar haqida shu yerda eslatib turamiz. O'chirish uchun /stop yuboring."
    elif text.startswith("/stop"):
        NotificationPreference.objects.filter(telegram_chat_id=chat_id).update(telegram_chat_id="", telegram_linked_at=None)
        reply = "Bildirishnomalar o'chirildi. Qayta yoqish uchun saytdan Telegram'ni ulang."
    elif text.startswith("/upcoming"):
        reply = upcoming_text()
    elif text.startswith("/help"):
        reply = HELP_TEXT
    if reply and notifier:
        try:
            notifier.send(chat_id, reply)
        except TelegramError as exc:
            logger.warning("Telegram reply failed: %s", exc)
    return reply


def format_reminder(contest: ExternalContest, minutes: int) -> str:
    local = contest.start_time.astimezone(ZoneInfo(settings.TIME_ZONE))
    hours, mins = divmod(contest.duration_seconds // 60, 60)
    length = f"{hours} soat {mins} daqiqa" if mins else f"{hours} soat"
    return (
        f"⏰ {contest.get_platform_display()}: {contest.name}\n"
        f"{minutes} daqiqadan keyin boshlanadi — {local:%d.%m.%Y %H:%M} (Toshkent vaqti), davomiyligi {length}.\n"
        f"{contest.url}"
    )


def send_contest_reminders(now=None) -> int:
    """Send each user at most one reminder per contest, within their chosen lead time."""
    notifier = get_notifier()
    if notifier is None:
        return 0
    now = now or timezone.now()
    max_lead = max(NotificationPreference.objects.filter(contest_reminders=True).values_list("remind_minutes_before", flat=True), default=0)
    if not max_lead:
        return 0
    contests = list(ExternalContest.objects.filter(start_time__gt=now, start_time__lte=now + timedelta(minutes=max_lead)))
    prefs = NotificationPreference.objects.filter(contest_reminders=True).exclude(telegram_chat_id="").select_related("user")
    sent = 0
    for pref in prefs:
        for contest in contests:
            if contest.platform not in (pref.platforms or []):
                continue
            minutes_left = int((contest.start_time - now).total_seconds() // 60)
            if minutes_left > pref.remind_minutes_before:
                continue
            try:
                with transaction.atomic():
                    log = NotificationLog.objects.create(user=pref.user, contest=contest, channel="telegram")
            except IntegrityError:
                continue  # already reminded
            try:
                notifier.send(pref.telegram_chat_id, format_reminder(contest, max(minutes_left, 1)))
                sent += 1
            except TelegramError as exc:
                log.ok = False
                log.error = str(exc)[:300]
                log.save(update_fields=["ok", "error"])
    return sent
