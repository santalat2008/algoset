import hmac
import json

from django.conf import settings
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import services

ALLOWED_LEADS = (10, 15, 30, 60, 120, 180, 1440)
ALLOWED_PLATFORMS = ("codeforces", "leetcode")


def pref_data(pref) -> dict:
    return {
        "telegram_linked": pref.telegram_linked, "telegram_linked_at": pref.telegram_linked_at,
        "contest_reminders": pref.contest_reminders, "remind_minutes_before": pref.remind_minutes_before,
        "platforms": pref.platforms, "allowed_leads": ALLOWED_LEADS, "allowed_platforms": ALLOWED_PLATFORMS,
        "telegram_available": bool(getattr(settings, "TELEGRAM_BOT_TOKEN", "")),
    }


class PreferenceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response(pref_data(services.preference_for(request.user)))

    def patch(self, request):
        pref = services.preference_for(request.user)
        data = request.data
        if "contest_reminders" in data:
            pref.contest_reminders = bool(data["contest_reminders"])
        if "remind_minutes_before" in data:
            try:
                lead = int(data["remind_minutes_before"])
            except (TypeError, ValueError):
                lead = -1
            if lead not in ALLOWED_LEADS:
                return Response({"detail": "Noto'g'ri vaqt."}, status=status.HTTP_400_BAD_REQUEST)
            pref.remind_minutes_before = lead
        if "platforms" in data:
            platforms = data["platforms"]
            if not isinstance(platforms, list) or any(p not in ALLOWED_PLATFORMS for p in platforms):
                return Response({"detail": "Noto'g'ri platforma."}, status=status.HTTP_400_BAD_REQUEST)
            pref.platforms = sorted(set(platforms))
        pref.save()
        return Response(pref_data(pref))


class TelegramLinkView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        if not getattr(settings, "TELEGRAM_BOT_TOKEN", ""):
            return Response({"detail": "Telegram bot hali sozlanmagan."}, status=status.HTTP_503_SERVICE_UNAVAILABLE)
        return Response(services.telegram_link(request.user))

    def delete(self, request):
        pref = services.preference_for(request.user)
        pref.telegram_chat_id = ""
        pref.telegram_linked_at = None
        pref.save(update_fields=["telegram_chat_id", "telegram_linked_at"])
        return Response(status=status.HTTP_204_NO_CONTENT)


class TelegramWebhookView(APIView):
    """Telegram calls this URL; both the path secret and the secret-token header must match."""

    permission_classes = [AllowAny]
    authentication_classes = []
    throttle_classes = []

    def post(self, request, secret):
        expected = getattr(settings, "TELEGRAM_WEBHOOK_SECRET", "")
        header = request.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if not expected or not hmac.compare_digest(secret, expected) or not hmac.compare_digest(header, expected):
            return Response(status=status.HTTP_404_NOT_FOUND)
        try:
            update = request.data if isinstance(request.data, dict) else json.loads(request.body)
        except ValueError:
            return Response(status=status.HTTP_400_BAD_REQUEST)
        services.handle_update(update)
        return Response({"ok": True})
