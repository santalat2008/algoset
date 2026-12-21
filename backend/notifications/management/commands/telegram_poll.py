"""Long-polling bot worker for local development (no public HTTPS URL needed).

Production should use the webhook (telegram_set_webhook) instead; Telegram refuses
getUpdates while a webhook is set, so polling stops unless --drop-webhook is given.
"""

import logging
import time

from django.core.management.base import BaseCommand, CommandError

from notifications.services import handle_update
from notifications.telegram import TelegramError, get_notifier

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Run the Telegram bot with long polling (/start linking, /upcoming, /stop, /help)."

    def add_arguments(self, parser):
        parser.add_argument("--drop-webhook", action="store_true", help="Delete an existing webhook first.")
        parser.add_argument("--once", action="store_true", help="Process one batch of updates and exit.")
        parser.add_argument("--timeout", type=int, default=30, help="Long-poll timeout in seconds.")

    def handle(self, *args, **opts):
        notifier = get_notifier()
        if notifier is None:
            raise CommandError("TELEGRAM_BOT_TOKEN is not set (environment, .env or backend/.env).")
        try:
            me = notifier.get_me()
            hook = notifier.get_webhook_info()
            if hook.get("url"):
                if not opts["drop_webhook"]:
                    raise CommandError("A webhook is set for this bot; polling would conflict. Re-run with --drop-webhook.")
                notifier.delete_webhook()
        except TelegramError as exc:
            raise CommandError(str(exc))
        self.stdout.write(self.style.SUCCESS(f"Polling as @{me.get('username')} (Ctrl+C to stop)"))
        offset = None
        while True:
            try:
                updates = notifier.get_updates(offset, timeout=0 if opts["once"] else opts["timeout"])
            except TelegramError as exc:
                logger.warning("getUpdates failed: %s", exc)
                if opts["once"]:
                    raise CommandError(str(exc))
                time.sleep(5)
                continue
            for update in updates:
                offset = update["update_id"] + 1
                try:
                    reply = handle_update(update)
                except Exception:  # one bad update must not kill the worker
                    logger.exception("Failed to handle update %s", update.get("update_id"))
                    continue
                command = ((update.get("message") or {}).get("text") or "").split(" ")[0]
                if reply:
                    self.stdout.write(f"update {update['update_id']}: {command} -> replied")
            if opts["once"]:
                if offset is not None:
                    notifier.get_updates(offset, timeout=0)  # acknowledge the batch
                return
