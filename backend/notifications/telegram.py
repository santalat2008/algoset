"""Telegram Bot API adapter (https://core.telegram.org/bots/api).

Needs TELEGRAM_BOT_TOKEN (from @BotFather). Without it the notifier is disabled and
nothing is sent. The bot token never leaves the server.
"""

import logging

import httpx
from django.conf import settings

logger = logging.getLogger(__name__)


class TelegramError(Exception):
    pass


class TelegramNotifier:
    def __init__(self, token: str, transport=None):
        self.token = token
        self.client = httpx.Client(base_url=f"https://api.telegram.org/bot{token}/", timeout=15.0, transport=transport)

    @property
    def enabled(self) -> bool:
        return bool(self.token)

    def call(self, method: str, **payload) -> dict:
        try:
            resp = self.client.post(method, json=payload)
            data = resp.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise TelegramError(f"Telegram unreachable: {exc}") from exc
        if not data.get("ok"):
            raise TelegramError(data.get("description", f"HTTP {resp.status_code}"))
        return data.get("result")

    def send(self, chat_id: str, text: str) -> None:
        self.call("sendMessage", chat_id=chat_id, text=text, disable_web_page_preview=True)

    def set_webhook(self, url: str, secret: str) -> None:
        self.call("setWebhook", url=url, secret_token=secret, allowed_updates=["message"])


_override = None


def get_notifier():
    if _override is not None:
        return _override
    token = getattr(settings, "TELEGRAM_BOT_TOKEN", "")
    return TelegramNotifier(token) if token else None


def set_notifier_override(notifier) -> None:
    global _override
    _override = notifier
