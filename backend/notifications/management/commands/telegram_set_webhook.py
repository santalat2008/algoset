from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from notifications.telegram import TelegramError, get_notifier


class Command(BaseCommand):
    help = "Register the Telegram webhook: <BACKEND_PUBLIC_URL>/api/notifications/telegram/webhook/<secret>/"

    def handle(self, *args, **opts):
        notifier = get_notifier()
        secret = getattr(settings, "TELEGRAM_WEBHOOK_SECRET", "")
        base = getattr(settings, "BACKEND_PUBLIC_URL", "").rstrip("/")
        if notifier is None or not secret or not base:
            raise CommandError("Set TELEGRAM_BOT_TOKEN, TELEGRAM_WEBHOOK_SECRET and BACKEND_PUBLIC_URL first.")
        url = f"{base}/api/notifications/telegram/webhook/{secret}/"
        try:
            notifier.set_webhook(url, secret)
        except TelegramError as exc:
            raise CommandError(str(exc)) from exc
        self.stdout.write(self.style.SUCCESS(f"Webhook set: {base}/api/notifications/telegram/webhook/***/"))
