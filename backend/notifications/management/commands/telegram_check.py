from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

from notifications.telegram import TelegramError, get_notifier


class Command(BaseCommand):
    help = "Live check of TELEGRAM_BOT_TOKEN: getMe + webhook status. Never prints the token."

    def handle(self, *args, **opts):
        notifier = get_notifier()
        if notifier is None:
            raise CommandError("TELEGRAM_BOT_TOKEN is not set (environment, .env or backend/.env).")
        try:
            me = notifier.get_me()
            hook = notifier.get_webhook_info()
        except TelegramError as exc:
            raise CommandError(f"Telegram rejected the token or is unreachable: {exc}")
        username = me.get("username", "")
        self.stdout.write(self.style.SUCCESS(f"Token OK: @{username} (id {me.get('id')}, is_bot={me.get('is_bot')})"))
        configured = getattr(settings, "TELEGRAM_BOT_USERNAME", "").lstrip("@")
        if configured and configured.lower() != username.lower():
            self.stdout.write(self.style.WARNING(f"TELEGRAM_BOT_USERNAME is '{configured}' but the token belongs to @{username}."))
        elif not configured:
            self.stdout.write(f"TELEGRAM_BOT_USERNAME not set: deep links will use @{username} (from getMe).")
        if hook.get("url"):
            mode = "webhook"
            # The URL carries the webhook secret in its path: show only the host part.
            shown = hook["url"].split("/api/")[0] + "/api/notifications/telegram/webhook/***/"
            self.stdout.write(f"Mode: webhook -> {shown}; pending updates: {hook.get('pending_update_count', 0)}")
            if hook.get("last_error_message"):
                self.stdout.write(self.style.WARNING(f"Last webhook error: {hook['last_error_message']}"))
        else:
            mode = "polling"
            self.stdout.write(f"Mode: no webhook set (use `manage.py telegram_poll`); pending updates: {hook.get('pending_update_count', 0)}")
        self.stdout.write(f"mode={mode}")
