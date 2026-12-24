import json
from datetime import timedelta

import httpx
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APITestCase

from core.models import User
from learning.models import Lesson, LessonProblem, Module, Solve, Track, UserLessonState

from . import services
from .clients import (AcceptedSolve, CodeforcesClient, LeetCodeClient, PlatformError, Profile, RobocontestClient,
                      set_client_override)
from .models import CatalogProblem, ExternalProblem, LinkedAccount


class FakeClient:
    def __init__(self, platform, profiles=None, accepted=None, compile_errors=None):
        self.platform = platform
        self.profiles = profiles or {}
        self.accepted_by = accepted or {}
        self.compile_errors = compile_errors or set()
        self.calls = []

    def profile(self, handle):
        self.calls.append(("profile", handle))
        if handle not in self.profiles:
            raise PlatformError("not found")
        return self.profiles[handle]

    def accepted(self, handle, count=None):
        self.calls.append(("accepted", handle))
        return [AcceptedSolve(pid, 1700000000) for pid in self.accepted_by.get(handle, [])]

    def has_compile_error_since(self, handle, problem_id, since):
        return (handle, problem_id) in self.compile_errors


class IntegrationBase(APITestCase):
    def setUp(self):
        from django.core.cache import cache

        cache.clear()  # DRF throttle counters live in the cache; keep tests independent
        self.cf = FakeClient("codeforces", profiles={"tourist": Profile("tourist", 3500, 3800, 250)})
        self.lc = FakeClient("leetcode", profiles={"lcuser": Profile("lcuser", 2100, None, 30, 500, about="")})
        set_client_override("codeforces", self.cf)
        set_client_override("leetcode", self.lc)
        self.addCleanup(set_client_override, "codeforces", None)
        self.addCleanup(set_client_override, "leetcode", None)
        self.user = User.objects.create_user(username="u1", email="u1@x.uz", password="pw-123456!")
        self.client.force_authenticate(self.user)


class LinkingTests(IntegrationBase):
    def test_codeforces_link_requires_compile_error_proof(self):
        res = self.client.post("/api/integrations/accounts/", {"platform": "codeforces", "handle": "tourist"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertEqual(res.data["status"], "pending")
        self.assertIn("1A", res.data["instructions"])
        self.assertEqual(self.client.post("/api/integrations/accounts/codeforces/verify/").status_code, 409)
        self.cf.compile_errors.add(("tourist", "1A"))
        res = self.client.post("/api/integrations/accounts/codeforces/verify/")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.data["status"], "verified")
        self.assertEqual(res.data["rating"], 3500)

    def test_codeforces_verification_window_expires(self):
        self.client.post("/api/integrations/accounts/", {"platform": "codeforces", "handle": "tourist"}, format="json")
        LinkedAccount.objects.update(verification_started_at=timezone.now() - timedelta(hours=1))
        self.cf.compile_errors.add(("tourist", "1A"))
        self.assertEqual(self.client.post("/api/integrations/accounts/codeforces/verify/").status_code, 400)

    def test_leetcode_link_uses_profile_token(self):
        res = self.client.post("/api/integrations/accounts/", {"platform": "leetcode", "handle": "lcuser"}, format="json")
        token = res.data["verification_token"]
        self.assertTrue(token.startswith("algoset-"))
        self.assertEqual(self.client.post("/api/integrations/accounts/leetcode/verify/").status_code, 409)
        self.lc.profiles["lcuser"].about = f"hello {token}"
        self.assertEqual(self.client.post("/api/integrations/accounts/leetcode/verify/").data["status"], "verified")

    def test_unknown_handle(self):
        res = self.client.post("/api/integrations/accounts/", {"platform": "codeforces", "handle": "nobody"}, format="json")
        self.assertEqual(res.status_code, 400)

    def test_robocontest_link_requires_compile_error_on_a0001(self):
        rc = FakeClient("robocontest", profiles={"rcuser": Profile("rcuser", None, None, 0)}, accepted={"rcuser": ["R001B"]})
        set_client_override("robocontest", rc)
        self.addCleanup(set_client_override, "robocontest", None)
        self.assertEqual(self.client.post("/api/integrations/accounts/", {"platform": "robocontest", "handle": "ghost"},
                                          format="json").status_code, 400)
        res = self.client.post("/api/integrations/accounts/", {"platform": "robocontest", "handle": "rcuser"}, format="json")
        self.assertEqual(res.status_code, 201)
        self.assertIn("A0001", res.data["instructions"])
        self.assertEqual(self.client.post("/api/integrations/accounts/robocontest/verify/").status_code, 409)
        rc.compile_errors.add(("rcuser", "A0001"))
        self.assertEqual(self.client.post("/api/integrations/accounts/robocontest/verify/").data["status"], "verified")
        # Robocontest has no public rating: it never enters the combined rating.
        self.assertIsNone(self.client.get("/api/integrations/ratings/me/").data["combined"])
        # A bonus Robocontest problem is credited from the user's accepted attempts.
        ext = ExternalProblem.objects.create(platform="robocontest", external_id="R001B", title="Virus 2",
                                             url="https://robocontest.uz/tasks/R001B", difficulty="Easy")
        res = self.client.post(f"/api/integrations/problems/{ext.id}/check/")
        self.assertEqual((res.status_code, res.data["solved"], res.data["points"]), (200, True, 10))

    def test_verified_handle_cannot_be_claimed_twice(self):
        other = User.objects.create_user(username="u2", email="u2@x.uz", password="pw-123456!")
        LinkedAccount.objects.create(user=other, platform="codeforces", handle="tourist", status="verified")
        res = self.client.post("/api/integrations/accounts/", {"platform": "codeforces", "handle": "tourist"}, format="json")
        self.assertEqual(res.status_code, 400)

    def test_unlink(self):
        LinkedAccount.objects.create(user=self.user, platform="codeforces", handle="tourist", status="verified")
        self.assertEqual(self.client.delete("/api/integrations/accounts/codeforces/").status_code, 204)
        self.assertFalse(LinkedAccount.objects.exists())


class ExternalSolveTests(IntegrationBase):
    def setUp(self):
        super().setUp()
        py = Track.objects.create(slug="python", title="Python", order=1)
        algo = Track.objects.create(slug="algorithms", title="Algo", order=2, requires_track=py)
        pm = Module.objects.create(track=py, slug="p-m1", title="P", order=1)
        Lesson.objects.create(module=pm, slug="p1", title="P1", order=1)
        m = Module.objects.create(track=algo, slug="a-m1", title="M", order=1)
        self.l1 = Lesson.objects.create(module=m, slug="a1", title="A1", order=1)
        self.l2 = Lesson.objects.create(module=m, slug="a2", title="A2", order=2)
        self.e1 = ExternalProblem.objects.create(platform="codeforces", external_id="4A", title="Watermelon", url="https://x", rating=800)
        self.e2 = ExternalProblem.objects.create(platform="codeforces", external_id="1A", title="Theatre", url="https://x", rating=1000)
        self.bonus = ExternalProblem.objects.create(platform="leetcode", external_id="two-sum", title="Two Sum", url="https://x", difficulty="Easy")
        LessonProblem.objects.create(lesson=self.l1, external_problem=self.e1, order=1, is_required=True)
        LessonProblem.objects.create(lesson=self.l1, external_problem=self.e2, order=2, is_required=True)
        LessonProblem.objects.create(lesson=self.l1, external_problem=self.bonus, order=3, is_required=False)
        self.locked = ExternalProblem.objects.create(platform="codeforces", external_id="71A", title="W", url="https://x", rating=800)
        LessonProblem.objects.create(lesson=self.l2, external_problem=self.locked, order=1, is_required=True)

    def link(self):
        return LinkedAccount.objects.create(user=self.user, platform="codeforces", handle="tourist", status="verified")

    def test_check_requires_linked_account_and_unlocked_lesson(self):
        res = self.client.post(f"/api/integrations/problems/{self.e1.id}/check/")
        self.assertEqual(res.status_code, 403)  # algorithms track still locked (python not done)
        Track.objects.filter(slug="algorithms").update(requires_track=None)
        res = self.client.post(f"/api/integrations/problems/{self.e1.id}/check/")
        self.assertEqual(res.status_code, 400)
        self.assertIn("bog'lang", res.data["detail"])

    def test_verified_solves_complete_lesson_and_award_points_once(self):
        Track.objects.filter(slug="algorithms").update(requires_track=None)
        self.link()
        self.client.post("/api/learn/lessons/a1/read/")
        self.assertEqual(self.client.post(f"/api/integrations/problems/{self.e1.id}/check/").data["solved"], False)
        self.cf.accepted_by["tourist"] = ["4A", "1A"]
        r1 = self.client.post(f"/api/integrations/problems/{self.e1.id}/check/").data
        self.assertEqual((r1["solved"], r1["new"], r1["points"]), (True, True, 8))
        r1b = self.client.post(f"/api/integrations/problems/{self.e1.id}/check/").data
        self.assertEqual((r1b["solved"], r1b["new"]), (True, False))
        self.assertEqual(self.client.get("/api/learn/lessons/a2/").status_code, 403)
        self.client.post(f"/api/integrations/problems/{self.e2.id}/check/")
        self.assertEqual(self.client.get("/api/learn/lessons/a2/").status_code, 200)
        self.user.refresh_from_db()
        self.assertEqual(self.user.xp, 8 + 10)
        lesson = self.client.get("/api/learn/lessons/a1/").data
        self.assertTrue(all(p["account_linked"] for p in lesson["problems"] if p["platform"] == "codeforces"))

    def test_sync_records_curated_solves_only(self):
        acc = self.link()
        self.cf.accepted_by["tourist"] = ["4A", "999Z"]
        new = services.sync_account(acc)
        self.assertEqual([s.external_problem_id for s in new], [self.e1.id])
        self.assertEqual(services.sync_account(acc), [])
        self.assertEqual(Solve.objects.filter(user=self.user).count(), 1)

    def test_unverified_account_is_ignored(self):
        acc = LinkedAccount.objects.create(user=self.user, platform="codeforces", handle="tourist")
        self.cf.accepted_by["tourist"] = ["4A"]
        self.assertEqual(services.sync_account(acc), [])


class CombinedRatingTests(TestCase):
    def acc(self, platform, rating, contests, status="verified"):
        return LinkedAccount(platform=platform, handle="h", rating=rating, rated_contests=contests, status=status)

    def test_mapping_and_weights(self):
        self.assertEqual(services.cf_equivalent("codeforces", 1500), 1500)
        self.assertEqual(services.cf_equivalent("leetcode", 1500), 1100)
        self.assertEqual(round(services.cf_equivalent("leetcode", 2000)), 1775)
        r = services.combined_rating([self.acc("codeforces", 1600, 3), self.acc("leetcode", 1900, 3)])
        self.assertEqual(r["combined"], round((1600 + 1650) / 2))
        r = services.combined_rating([self.acc("codeforces", 2000, 63), self.acc("leetcode", 1500, 1)])
        self.assertGreater(r["combined"], 1800)

    def test_ignores_unverified_and_unrated(self):
        r = services.combined_rating([self.acc("codeforces", 1600, 0), self.acc("leetcode", 2000, 5, status="pending")])
        self.assertIsNone(r["combined"])

    def test_leaderboard_and_me(self):
        u = User.objects.create_user(username="r1", email="r1@x.uz", password="pw-123456!")
        LinkedAccount.objects.create(user=u, platform="codeforces", handle="a", status="verified", rating=1700, rated_contests=10)
        from rest_framework.test import APIClient

        c = APIClient()
        board = c.get("/api/integrations/ratings/leaderboard/").data
        self.assertEqual(board[0]["username"], "r1")
        self.assertEqual(board[0]["combined"], 1700)
        c.force_authenticate(u)
        self.assertEqual(c.get("/api/integrations/ratings/me/").data["combined"], 1700)


class ClientTests(TestCase):
    """HTTP clients against canned platform responses."""

    def test_codeforces_parsing(self):
        def handler(request):
            m = request.url.path.rsplit("/", 1)[-1]
            if m == "user.info":
                return httpx.Response(200, json={"status": "OK", "result": [{"handle": "Tourist", "rating": 3500, "maxRating": 3800}]})
            if m == "user.rating":
                return httpx.Response(200, json={"status": "OK", "result": [{}, {}]})
            if m == "user.status":
                return httpx.Response(200, json={"status": "OK", "result": [
                    {"verdict": "OK", "problem": {"contestId": 4, "index": "A"}, "creationTimeSeconds": 10},
                    {"verdict": "WRONG_ANSWER", "problem": {"contestId": 1, "index": "A"}, "creationTimeSeconds": 11},
                    {"verdict": "COMPILATION_ERROR", "problem": {"contestId": 1, "index": "A"}, "creationTimeSeconds": 500},
                ]})
            if m == "contest.list":
                return httpx.Response(200, json={"status": "OK", "result": [
                    {"id": 2000, "name": "Round", "phase": "BEFORE", "startTimeSeconds": 4102444800, "durationSeconds": 7200},
                    {"id": 1999, "name": "Old", "phase": "FINISHED", "startTimeSeconds": 1, "durationSeconds": 7200},
                ]})
            return httpx.Response(400, json={"status": "FAILED", "comment": "handle: not found"})

        c = CodeforcesClient(transport=httpx.MockTransport(handler))
        p = c.profile("tourist")
        self.assertEqual((p.handle, p.rating, p.rated_contests), ("Tourist", 3500, 2))
        self.assertEqual([a.problem_id for a in c.accepted("tourist")], ["4A"])
        self.assertTrue(c.has_compile_error_since("tourist", "1A", 400))
        self.assertFalse(c.has_compile_error_since("tourist", "1A", 600))
        self.assertEqual([x.external_id for x in c.upcoming_contests()], ["2000"])
        with self.assertRaises(PlatformError):
            c.call("user.unknown")

    def test_robocontest_parsing(self):
        attempts = [
            {"user": {"username": "RcUser"}, "task": {"number": "R001B"}, "status": 9, "created_at": "2026-12-01T10:00:00.000000Z"},
            {"user": {"username": "RcUser"}, "task": {"number": "A0001"}, "status": 5, "created_at": "2026-12-01T09:00:00.000000Z"},
            {"user": {"username": "RcUser"}, "task": {"number": "M007B"}, "status": 8, "created_at": "2026-12-01T08:00:00.000000Z"},
        ]

        def handler(request):
            path = request.url.path
            if path.endswith("/attempts"):
                if request.url.params.get("username") != "rcuser":
                    return httpx.Response(422, json={"message": "The selected username is invalid."})
                return httpx.Response(200, json={"data": attempts, "meta": {"last_page": 1}})
            if path.endswith("/tasks/A0001"):
                return httpx.Response(200, json={"data": {"number": "A0001", "title": "A+B"}})
            if path.endswith("/tasks"):
                return httpx.Response(200, json={"data": [{"number": "A0001"}], "meta": {"last_page": 1}})
            return httpx.Response(404, json={"message": "Not found"})

        c = RobocontestClient(transport=httpx.MockTransport(handler))
        p = c.profile("rcuser")
        self.assertEqual((p.handle, p.rating, p.rated_contests), ("RcUser", None, 0))
        with self.assertRaises(PlatformError):
            c.profile("ghost")
        self.assertEqual([a.problem_id for a in c.accepted("rcuser")], ["R001B"])
        from datetime import datetime, timezone as dt_timezone

        since = int(datetime(2026, 12, 1, 8, 30, tzinfo=dt_timezone.utc).timestamp())
        self.assertTrue(c.has_compile_error_since("rcuser", "A0001", since))
        self.assertFalse(c.has_compile_error_since("rcuser", "A0001", since + 3600))
        self.assertEqual(c.question("A0001")["title"], "A+B")
        self.assertIsNone(c.question("ZZ999X"))

    def test_leetcode_parsing(self):
        def handler(request):
            body = json.loads(request.content)
            if "recentAc" in body["query"]:
                return httpx.Response(200, json={"data": {"recentAcSubmissionList": [{"titleSlug": "two-sum", "timestamp": "1700000000"}]}})
            return httpx.Response(200, json={"data": {
                "matchedUser": {"username": "lc", "profile": {"aboutMe": "algoset-abc"},
                                "submitStatsGlobal": {"acSubmissionNum": [{"difficulty": "All", "count": 321}]}},
                "userContestRanking": {"rating": 1834.6, "attendedContestsCount": 12},
            }})

        c = LeetCodeClient(transport=httpx.MockTransport(handler))
        p = c.profile("lc")
        self.assertEqual((p.rating, p.rated_contests, p.solved_count, p.about), (1835, 12, 321, "algoset-abc"))
        self.assertEqual([a.problem_id for a in c.accepted("lc")], ["two-sum"])


class VerifyExternalLinksCommandTests(TestCase):
    """The link checker against fake platform clients (no network)."""

    def test_reports_ok_mismatch_and_missing(self):
        from io import StringIO
        from pathlib import Path
        import tempfile

        from django.core.management import CommandError, call_command
        from django.test import override_settings

        class CF:
            def problemset(self):
                return {"4A": {"name": "Watermelon", "rating": 800}}

        class LC:
            def question(self, slug):
                return {"title": "Two Sum", "difficulty": "Easy", "isPaidOnly": False} if slug == "two-sum" else None

        class RC:
            def question(self, number):
                return {"number": number, "title": "A+B"} if number == "A0001" else None

        for name, client in (("codeforces", CF()), ("leetcode", LC()), ("robocontest", RC())):
            set_client_override(name, client)
            self.addCleanup(set_client_override, name, None)

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "problems" / "algorithms").mkdir(parents=True)
            (root / "problems" / "algorithms" / "x.toml").write_text(
                '[[external]]\nlesson="l"\nplatform="codeforces"\nid="4A"\ntitle="Watermelon"\nrating=800\n'
                '[[external]]\nlesson="l"\nplatform="codeforces"\nid="1A"\ntitle="Theatre"\n'
                '[[external]]\nlesson="l"\nplatform="leetcode"\nid="two-sum"\ntitle="Two Sum"\ndifficulty="Easy"\n'
                '[[external]]\nlesson="l"\nplatform="robocontest"\nid="A0001"\ntitle="A + B"\n',
                encoding="utf-8",
            )
            out = StringIO()
            with override_settings(CONTENT_ROOT=root), self.assertRaises(CommandError):
                call_command("verify_external_links", "--delay", "0", stdout=out)
        text = out.getvalue()
        self.assertIn("MISSING", text)          # CF 1A not in the fake problemset
        self.assertIn("MISMATCH", text)         # Robocontest title differs
        self.assertIn("codeforces: 2 links (missing=1, ok=1)", text)
        self.assertIn("leetcode: 1 links (ok=1)", text)


class CatalogTests(APITestCase):
    class Fake:
        def __init__(self, entries):
            self.entries = entries

        def catalog(self):
            return self.entries

    def setUp(self):
        from .clients import CatalogEntry

        self.entry = CatalogEntry
        self.fake = self.Fake([
            CatalogEntry("4A", "Watermelon", "https://codeforces.com/problemset/problem/4/A", 800, "easy", ["math"], 500),
            CatalogEntry("1A", "Theatre Square", "https://codeforces.com/problemset/problem/1/A", 1000, "easy", ["math"], 900),
        ])
        set_client_override("codeforces", self.fake)
        self.addCleanup(set_client_override, "codeforces", None)

    def test_sync_is_an_upsert_and_list_is_filtered(self):
        services.sync_catalog_for("codeforces")
        self.fake.entries = [self.entry("4A", "Watermelon!", "https://codeforces.com/problemset/problem/4/A", 800, "easy", ["math"], 501)]
        services.sync_catalog_for("codeforces")
        data = self.client.get("/api/integrations/catalog/?platform=codeforces").data
        self.assertEqual(data["count"], 2)
        self.assertEqual([r["external_id"] for r in data["results"]], ["1A", "4A"])
        found = self.client.get("/api/integrations/catalog/?platform=codeforces&q=melon").data["results"]
        self.assertEqual(found[0]["title"], "Watermelon!")
        self.assertEqual(self.client.get("/api/integrations/catalog/?platform=codeforces&level=hard").data["count"], 0)

    def test_solved_marks_without_points(self):
        services.sync_catalog_for("codeforces")
        u = User.objects.create_user(username="cat1", email="cat1@x.uz", password="pw-123456!")
        LinkedAccount.objects.create(user=u, platform="codeforces", handle="h", status="verified", solved_ids=["4A"])
        self.client.force_authenticate(u)
        rows = self.client.get("/api/integrations/catalog/?platform=codeforces").data["results"]
        self.assertEqual({r["external_id"]: r["solved"] for r in rows}, {"1A": False, "4A": True})
        self.assertEqual(self.client.get("/api/integrations/catalog/?platform=codeforces&random=1").data["external_id"], "1A")
        self.assertFalse(Solve.objects.filter(user=u).exists())

    def test_client_parsing(self):
        def cf(request):
            return httpx.Response(200, json={"status": "OK", "result": {
                "problems": [{"contestId": 4, "index": "A", "name": "Watermelon", "rating": 800, "tags": ["math"]}],
                "problemStatistics": [{"contestId": 4, "index": "A", "solvedCount": 7}]}})

        def rc(request):
            page = int(request.url.params.get("page", 1))
            return httpx.Response(200, json={"data": [{"number": f"A000{page}", "title": "T", "difficulty": "easy",
                                                       "categories": [{"name": "Oson"}], "ac": 3}],
                                             "meta": {"last_page": 2}})

        got = CodeforcesClient(transport=httpx.MockTransport(cf)).catalog()
        self.assertEqual((got[0].external_id, got[0].solved_count, got[0].level), ("4A", 7, "easy"))
        got = RobocontestClient(transport=httpx.MockTransport(rc)).catalog(pause_seconds=0)
        self.assertEqual([e.external_id for e in got], ["A0001", "A0002"])


class VisitCounterTests(APITestCase):
    def test_each_browser_counts_once(self):
        visitor = "a" * 32
        for _ in range(3):
            self.assertEqual(self.client.post("/api/stats/visit/", {"visitor": visitor}, format="json").status_code, 204)
        self.client.post("/api/stats/visit/", {"visitor": "b" * 32}, format="json")
        self.assertEqual(self.client.post("/api/stats/visit/", {"visitor": "x"}, format="json").status_code, 400)
        stats = self.client.get("/api/stats/").data
        self.assertEqual((stats["visitors_count"], stats["visitors_today"]), (2, 2))


class CatalogRatingFilterTests(APITestCase):
    def test_min_and_max_rating(self):
        for rating in (800, 1200, 1900):
            CatalogProblem.objects.create(platform="codeforces", external_id=f"{rating}A", title="t", url="https://x.example", rating=rating)

        def ratings(query):
            data = self.client.get(f"/api/integrations/catalog/?platform=codeforces&{query}").data
            return sorted(row["rating"] for row in data["results"])

        self.assertEqual(ratings("min_rating=1200"), [1200, 1900])
        self.assertEqual(ratings("min_rating=900&max_rating=1200"), [1200])
        self.assertEqual(ratings("min_rating=abc&max_rating="), [800, 1200, 1900])
