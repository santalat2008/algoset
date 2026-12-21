"""Telegram Bot API adapter (https://core.telegram.org/bots/api).

Needs TELEGRAM_BOT_TOKEN (from @BotFather). Without it the notifier is disabled and
nothing is sent. The token is part of every Bot API URL, so it must never reach logs:
errors are redacted here and httpx request logging is silenced in settings.LOGGING.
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
        self.client = httpx.Client(base_url=f"https://api.telegram.org/bot{token}/", timeout=40.0, transport=transport)

    @property
    def enabled(self) -> bool:
        return bool(self.token)

    def _redact(self, text: str) -> str:
        return text.replace(self.token, "***") if self.token else text

    def call(self, method: str, http_timeout: float | None = None, **payload):
        try:
            resp = self.client.post(method, json=payload, **({"timeout": http_timeout} if http_timeout else {}))
            data = resp.json()
        except (httpx.HTTPError, ValueError) as exc:
            raise TelegramError(self._redact(f"Telegram unreachable: {exc}")) from None
        if not data.get("ok"):
            raise TelegramError(self._redact(data.get("description", f"HTTP {resp.status_code}")))
        return data.get("result")

    def send(self, chat_id: str, text: str) -> None:
        self.call("sendMessage", chat_id=chat_id, text=text, disable_web_page_preview=True)

    def get_me(self) -> dict:
        return self.call("getMe")

    def get_webhook_info(self) -> dict:
        return self.call("getWebhookInfo")

    def set_webhook(self, url: str, secret: str) -> None:
        self.call("setWebhook", url=url, secret_token=secret, allowed_updates=["message"])

    def delete_webhook(self) -> None:
        self.call("deleteWebhook", drop_pending_updates=False)

    def get_updates(self, offset: int | None, timeout: int = 30) -> list:
        payload = {"timeout": timeout, "allowed_updates": ["message"]}
        if offset is not None:
            payload["offset"] = offset
        return self.call("getUpdates", http_timeout=timeout + 10, **payload)


_override = None


def get_notifier():
    if _override is not None:
        return _override
    token = getattr(settings, "TELEGRAM_BOT_TOKEN", "")
    return TelegramNotifier(token) if token else None


def set_notifier_override(notifier) -> None:
    global _override
    _override = notifier
