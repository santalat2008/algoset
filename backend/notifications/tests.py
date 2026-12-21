import json
from datetime import datetime, timedelta, timezone as dt_timezone

import httpx
from django.test import TestCase, override_settings
from django.utils import timezone
from rest_framework.test import APITestCase

from core.models import User
from integrations.clients import Contest, PlatformUnavailable, set_client_override
from integrations.models import ExternalContest
from integrations.tasks import sync_upcoming_contests

from .models import NotificationLog, NotificationPreference
from .services import format_reminder, send_contest_reminders
from .telegram import TelegramError, TelegramNotifier, set_notifier_override


class FakeNotifier:
    def __init__(self, fail=False):
        self.sent = []
        self.fail = fail

    def send(self, chat_id, text):
        if self.fail:
            raise TelegramError("blocked by user")
        self.sent.append((chat_id, text))


class NotifierMixin:
    def setUp(self):
        super().setUp()
        self.notifier = FakeNotifier()
        set_notifier_override(self.notifier)
        self.addCleanup(set_notifier_override, None)


class ContestSyncTests(TestCase):
    def test_sync_upserts_and_survives_platform_failure(self):
        class CF:
            def upcoming_contests(self):
                return [Contest("2000", "Codeforces Round 1000", 4102444800, 7200, "https://codeforces.com/contests/2000")]

        class LC:
            def upcoming_contests(self):
                raise PlatformUnavailable("down")

        set_client_override("codeforces", CF())
        set_client_override("leetcode", LC())
        self.addCleanup(set_client_override, "codeforces", None)
        self.addCleanup(set_client_override, "leetcode", None)
        self.assertEqual(sync_upcoming_contests(), 1)
        self.assertEqual(sync_upcoming_contests(), 1)
        self.assertEqual(ExternalContest.objects.count(), 1)
        c = ExternalContest.objects.get()
        self.assertEqual(c.start_time.year, 2100)
        res = self.client.get("/api/integrations/contests/upcoming/")
        self.assertEqual(res.json()[0]["name"], "Codeforces Round 1000")


class ReminderTests(NotifierMixin, TestCase):
    def setUp(self):
        super().setUp()
        self.now = timezone.now()
        self.user = User.objects.create_user(username="r", email="r@x.uz", password="pw-123456!")
        self.pref = NotificationPreference.objects.create(user=self.user, telegram_chat_id="42", remind_minutes_before=60)
        self.soon = ExternalContest.objects.create(platform="codeforces", external_id="1", name="Div 2", url="https://cf/1",
                                                   start_time=self.now + timedelta(minutes=45), duration_seconds=7200)
        self.later = ExternalContest.objects.create(platform="codeforces", external_id="2", name="Div 3", url="https://cf/2",
                                                    start_time=self.now + timedelta(hours=5), duration_seconds=8100)
        self.lc = ExternalContest.objects.create(platform="leetcode", external_id="w1", name="Weekly", url="https://lc/w1",
                                                 start_time=self.now + timedelta(minutes=30), duration_seconds=5400)

    def test_sends_once_within_lead_time(self):
        self.assertEqual(send_contest_reminders(self.now), 2)
        self.assertEqual(send_contest_reminders(self.now), 0)
        self.assertEqual(NotificationLog.objects.count(), 2)
        texts = [t for _, t in self.notifier.sent]
        self.assertTrue(any("Div 2" in t and "45 daqiqadan keyin" in t for t in texts))
        self.assertFalse(any("Div 3" in t for t in texts))

    def test_respects_platform_choice_and_opt_out(self):
        self.pref.platforms = ["codeforces"]
        self.pref.save()
        self.assertEqual(send_contest_reminders(self.now), 1)
        self.pref.contest_reminders = False
        self.pref.save()
        NotificationLog.objects.all().delete()
        self.assertEqual(send_contest_reminders(self.now), 0)

    def test_unlinked_users_get_nothing_and_failures_are_logged(self):
        self.pref.telegram_chat_id = ""
        self.pref.save()
        self.assertEqual(send_contest_reminders(self.now), 0)
        self.pref.telegram_chat_id = "42"
        self.pref.save()
        set_notifier_override(FakeNotifier(fail=True))
        send_contest_reminders(self.now)
        self.assertTrue(NotificationLog.objects.filter(ok=False).exists())

    def test_message_uses_tashkent_time(self):
        c = ExternalContest(platform="codeforces", name="R", url="https://cf", duration_seconds=7200,
                            start_time=datetime(2026, 1, 1, 14, 35, tzinfo=dt_timezone.utc))
        self.assertIn("01.01.2026 19:35", format_reminder(c, 60))
        self.assertIn("2 soat", format_reminder(c, 60))


@override_settings(TELEGRAM_BOT_TOKEN="123:abc", TELEGRAM_BOT_USERNAME="algoset_bot", TELEGRAM_WEBHOOK_SECRET="s3cret")
class TelegramLinkTests(NotifierMixin, APITestCase):
    def setUp(self):
        super().setUp()
        self.user = User.objects.create_user(username="t", email="t@x.uz", password="pw-123456!")
        self.client.force_authenticate(self.user)

    def webhook(self, text, chat_id=777, secret="s3cret", header="s3cret"):
        self.client.force_authenticate(None)
        return self.client.post(f"/api/notifications/telegram/webhook/{secret}/",
                                data=json.dumps({"message": {"text": text, "chat": {"id": chat_id}}}),
                                content_type="application/json", HTTP_X_TELEGRAM_BOT_API_SECRET_TOKEN=header)

    def test_deep_link_flow(self):
        res = self.client.post("/api/notifications/telegram/")
        self.assertTrue(res.data["url"].startswith("https://t.me/algoset_bot?start="))
        code = res.data["code"]
        self.assertEqual(self.webhook(f"/start {code}").status_code, 200)
        pref = NotificationPreference.objects.get(user=self.user)
        self.assertEqual(pref.telegram_chat_id, "777")
        self.assertEqual(pref.telegram_link_code, "")
        self.assertIn("Tayyor", self.notifier.sent[-1][1])
        self.webhook(f"/start {code}", chat_id=888)  # code is single-use
        self.assertEqual(NotificationPreference.objects.get(user=self.user).telegram_chat_id, "777")
        self.webhook("/stop")
        self.assertEqual(NotificationPreference.objects.get(user=self.user).telegram_chat_id, "")

    def test_webhook_rejects_wrong_secret(self):
        self.assertEqual(self.webhook("/start x", secret="nope").status_code, 404)
        self.assertEqual(self.webhook("/start x", header="nope").status_code, 404)

    def test_preferences_validation(self):
        res = self.client.patch("/api/notifications/preferences/", {"remind_minutes_before": 30, "platforms": ["leetcode"]}, format="json")
        self.assertEqual((res.data["remind_minutes_before"], res.data["platforms"]), (30, ["leetcode"]))
        self.assertEqual(self.client.patch("/api/notifications/preferences/", {"remind_minutes_before": 7}, format="json").status_code, 400)
        self.assertEqual(self.client.patch("/api/notifications/preferences/", {"platforms": ["myspace"]}, format="json").status_code, 400)


class TelegramDisabledTests(APITestCase):
    @override_settings(TELEGRAM_BOT_TOKEN="")
    def test_link_unavailable_without_token(self):
        user = User.objects.create_user(username="d", email="d@x.uz", password="pw-123456!")
        self.client.force_authenticate(user)
        self.assertEqual(self.client.post("/api/notifications/telegram/").status_code, 503)
        self.assertEqual(send_contest_reminders(), 0)


class TelegramClientTests(TestCase):
    def test_send_and_error(self):
        calls = []

        def handler(request):
            calls.append((request.url.path, json.loads(request.content)))
            if request.url.path.endswith("sendMessage"):
                return httpx.Response(200, json={"ok": True, "result": {}})
            return httpx.Response(400, json={"ok": False, "description": "Bad Request: chat not found"})

        n = TelegramNotifier("123:abc", transport=httpx.MockTransport(handler))
        n.send("42", "salom")
        self.assertEqual(calls[0][0], "/bot123:abc/sendMessage")
        self.assertEqual(calls[0][1]["chat_id"], "42")
        with self.assertRaises(TelegramError):
            n.call("getMe")


FAKE_TOKEN = "123456:TEST-token-never-real"


class FakeBotAPI:
    """In-memory Bot API behind httpx.MockTransport: getMe, webhook info, getUpdates, sendMessage."""

    def __init__(self, updates=(), webhook_url=""):
        self.updates = list(updates)
        self.webhook_url = webhook_url
        self.sent = []
        self.calls = []

    def __call__(self, request):
        method = request.url.path.rsplit("/", 1)[-1]
        assert FAKE_TOKEN in request.url.path
        body = json.loads(request.content or b"{}")
        self.calls.append(method)
        if method == "getMe":
            result = {"id": 42, "is_bot": True, "username": "algoset_test_bot"}
        elif method == "getWebhookInfo":
            result = {"url": self.webhook_url, "pending_update_count": len(self.updates)}
        elif method == "deleteWebhook":
            self.webhook_url = ""
            result = True
        elif method == "getUpdates":
            offset = body.get("offset") or 0
            result = [u for u in self.updates if u["update_id"] >= offset]
        elif method == "sendMessage":
            self.sent.append((str(body["chat_id"]), body["text"]))
            result = {"message_id": len(self.sent)}
        else:
            return httpx.Response(404, json={"ok": False, "description": "Not Found"})
        return httpx.Response(200, json={"ok": True, "result": result})


def _msg(update_id, chat_id, text):
    return {"update_id": update_id, "message": {"chat": {"id": chat_id}, "text": text}}


@override_settings(TELEGRAM_BOT_TOKEN=FAKE_TOKEN, TELEGRAM_BOT_USERNAME="")
class TelegramPollingFlowTests(APITestCase):
    def setUp(self):
        from . import services

        services._bot_username_cache.clear()
        self.addCleanup(services._bot_username_cache.clear)
        self.user = User.objects.create_user(username="poller", password="pw-12345678")
        ExternalContest.objects.create(
            platform="codeforces", external_id="2001", name="Codeforces Round 1001 (Div. 2)",
            start_time=timezone.now() + timedelta(hours=3), duration_seconds=7200,
            url="https://codeforces.com/contests/2001",
        )

    def _use(self, api):
        set_notifier_override(TelegramNotifier(FAKE_TOKEN, transport=httpx.MockTransport(api)))
        self.addCleanup(set_notifier_override, None)

    def test_link_start_upcoming_help_stop_via_polling(self):
        from io import StringIO

        from django.core.management import call_command

        api = FakeBotAPI()
        self._use(api)
        self.client.force_authenticate(self.user)
        link = self.client.post("/api/notifications/telegram/").json()
        # Username comes from getMe when TELEGRAM_BOT_USERNAME is empty.
        self.assertTrue(link["url"].startswith("https://t.me/algoset_test_bot?start="))
        api.updates = [
            _msg(1, 777, f"/start {link['code']}"),
            _msg(2, 777, "/upcoming"),
            _msg(3, 777, "/help"),
            _msg(4, 777, "hello"),
        ]
        out = StringIO()
        call_command("telegram_poll", "--once", stdout=out)
        pref = NotificationPreference.objects.get(user=self.user)
        self.assertEqual(pref.telegram_chat_id, "777")
        texts = [t for _, t in api.sent]
        self.assertEqual(len(texts), 3)
        self.assertIn("Tayyor! poller", texts[0])
        self.assertIn("Codeforces Round 1001 (Div. 2)", texts[1])
        self.assertIn("Toshkent", texts[1])
        self.assertIn("/upcoming", texts[2])
        log = out.getvalue()
        self.assertNotIn(FAKE_TOKEN, log)
        self.assertNotIn(link["code"], log)  # the one-time code is not logged

        api.updates = [_msg(5, 777, "/stop")]
        call_command("telegram_poll", "--once", stdout=StringIO())
        pref.refresh_from_db()
        self.assertEqual(pref.telegram_chat_id, "")

    def test_polling_refuses_when_webhook_is_set(self):
        from django.core.management import CommandError, call_command

        api = FakeBotAPI(webhook_url="https://example.test/api/notifications/telegram/webhook/s3cret/")
        self._use(api)
        with self.assertRaises(CommandError):
            call_command("telegram_poll", "--once")
        self.assertNotIn("deleteWebhook", api.calls)

    def test_check_command_hides_token_and_webhook_secret(self):
        from io import StringIO

        from django.core.management import call_command

        api = FakeBotAPI(webhook_url="https://example.test/api/notifications/telegram/webhook/s3cret/")
        self._use(api)
        out = StringIO()
        call_command("telegram_check", stdout=out)
        text = out.getvalue()
        self.assertIn("@algoset_test_bot", text)
        self.assertIn("mode=webhook", text)
        self.assertNotIn(FAKE_TOKEN, text)
        self.assertNotIn("s3cret", text)

    def test_network_errors_are_redacted(self):
        def boom(request):
            raise httpx.ConnectError(f"cannot reach {request.url}")

        notifier = TelegramNotifier(FAKE_TOKEN, transport=httpx.MockTransport(boom))
        with self.assertRaises(TelegramError) as ctx:
            notifier.get_me()
        self.assertNotIn(FAKE_TOKEN, str(ctx.exception))
        self.assertIsNone(ctx.exception.__cause__)


class DotenvLoaderTests(TestCase):
    def test_parses_quotes_comments_and_never_overrides_real_env(self):
        import os
        import tempfile
        from pathlib import Path

        from config.settings import _load_dotenv

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / ".env"
            path.write_text(
                "# comment\nALGOSET_T1=plain # trailing\nexport ALGOSET_T2=\"quoted # kept\"\nALGOSET_T3=fromfile\n\nbad line\n",
                encoding="utf-8",
            )
            os.environ["ALGOSET_T3"] = "fromenv"
            try:
                _load_dotenv(path)
                self.assertEqual(os.environ["ALGOSET_T1"], "plain")
                self.assertEqual(os.environ["ALGOSET_T2"], "quoted # kept")
                self.assertEqual(os.environ["ALGOSET_T3"], "fromenv")
            finally:
                for k in ("ALGOSET_T1", "ALGOSET_T2", "ALGOSET_T3"):
                    os.environ.pop(k, None)
