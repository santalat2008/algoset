from io import StringIO
from pathlib import Path

from django.core.management import call_command
from rest_framework import status
from rest_framework.test import APITestCase

from core.models import Problem, ProblemVersion, Submission, TestCase as ProblemTestCase, User, VisibilityStatus
from judge.testing import LocalTestExecutor, use_executor
from learning import services
from learning.management.commands.import_content import default_content_root
from learning.models import Lesson, LessonProblem, Module, PointsLedger, Solve, Track, UserLessonState


def stdio_problem(slug, difficulty="Easy", tests=(("2 3", "5"),), author=None):
    author = author or User.objects.get_or_create(username="content", defaults={"email": "c@x.uz"})[0]
    problem = Problem.objects.create(
        slug=slug, title_uz=slug, title_en=slug, statement_uz="s", statement_en="s",
        difficulty=difficulty, author=author, visibility=VisibilityStatus.PUBLIC,
    )
    version = ProblemVersion.objects.create(
        problem=problem, version_number=1, is_published=True, status=ProblemVersion.Status.PUBLISHED,
        execution_mode=ProblemVersion.ExecutionMode.STANDARD_IO, checker_type=ProblemVersion.CheckerType.NORMALIZED,
        time_limit_ms=2000,
    )
    for i, (inp, out) in enumerate(tests, start=1):
        ProblemTestCase.objects.create(version=version, input_data=inp, expected_output=out, is_sample=(i == 1), order=i)
    return problem


SUM_SOLUTION = "a, b = map(int, input().split())\nprint(a + b)\n"


class GatingTests(APITestCase):
    def setUp(self):
        self.python = Track.objects.create(slug="python", title="Python", order=1)
        self.algo = Track.objects.create(slug="algorithms", title="Algoritmlar", order=2, requires_track=self.python)
        m1 = Module.objects.create(track=self.python, slug="py-m1", title="M1", order=1)
        m2 = Module.objects.create(track=self.python, slug="py-m2", title="M2", order=2)
        am = Module.objects.create(track=self.algo, slug="algo-m1", title="A1", order=1)
        self.l1 = Lesson.objects.create(module=m1, slug="l1", title="L1", order=1, body_html="<p>1</p>")
        self.l2 = Lesson.objects.create(module=m1, slug="l2", title="L2", order=2, body_html="<p>2</p>")
        self.l3 = Lesson.objects.create(module=m2, slug="l3", title="L3", order=1, body_html="<p>3</p>")
        self.a1 = Lesson.objects.create(module=am, slug="a1", title="A1", order=1, body_html="<p>a</p>")
        self.req_easy = stdio_problem("sum-easy", "Easy")
        self.req_hard = stdio_problem("sum-hard", "Hard")
        self.bonus = stdio_problem("sum-bonus", "Medium")
        LessonProblem.objects.create(lesson=self.l2, problem=self.req_easy, order=1, is_required=True)
        LessonProblem.objects.create(lesson=self.l2, problem=self.req_hard, order=2, is_required=True)
        LessonProblem.objects.create(lesson=self.l2, problem=self.bonus, order=3, is_required=False)
        self.student = User.objects.create_user(username="stu", email="stu@x.uz", password="pw-123456!")
        self.client.force_authenticate(self.student)

    def submit(self, problem, code=SUM_SOLUTION):
        with use_executor(LocalTestExecutor()):
            res = self.client.post(f"/api/problems/{problem.slug}/submit/", {"code": code}, format="json")
        return res

    def test_only_first_lesson_is_open_for_a_new_user(self):
        self.assertEqual(self.client.get("/api/learn/lessons/l1/").status_code, 200)
        res = self.client.get("/api/learn/lessons/l2/")
        self.assertEqual(res.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(res.data["previous_lesson"], "l1")
        self.assertEqual(self.client.post("/api/learn/lessons/l2/read/").status_code, 403)
        track = self.client.get("/api/learn/tracks/python/").data
        states = [l["state"] for m in track["modules"] for l in m["lessons"]]
        self.assertEqual(states, ["unlocked", "locked", "locked"])

    def test_reading_a_lesson_without_required_problems_completes_it(self):
        res = self.client.post("/api/learn/lessons/l1/read/")
        self.assertTrue(res.data["completed"])
        self.assertEqual(self.client.get("/api/learn/lessons/l2/").status_code, 200)
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 403)

    def test_problems_of_locked_lessons_are_blocked(self):
        self.assertEqual(self.client.get(f"/api/problems/{self.req_easy.slug}/").status_code, 403)
        self.assertEqual(self.submit(self.req_easy).status_code, 403)
        self.assertEqual(Submission.objects.count(), 0)
        # Listed on the problems page, but marked locked until its lesson opens.
        listed = self.client.get("/api/problems/").data["results"]
        item = next(p for p in listed if p["slug"] == self.req_easy.slug)
        self.assertTrue(item["course"]["locked"])

    def list_problems(self, query=""):
        res = self.client.get(f"/api/problems/?page_size=500{query}")
        self.assertEqual(res.status_code, 200)
        return res.data["results"]

    def test_problem_list_includes_lesson_problems_in_course_order(self):
        standalone = stdio_problem("standalone-sum")
        rows = self.list_problems()
        self.assertEqual([p["slug"] for p in rows], ["sum-easy", "sum-hard", "sum-bonus", standalone.slug])
        course = rows[2]["course"]
        self.assertEqual(course["lesson_slug"], "l2")
        self.assertEqual(course["track_slug"], "python")
        self.assertFalse(course["is_required"])
        self.assertTrue(rows[0]["course"]["is_required"])
        self.assertIsNone(rows[3]["course"])
        self.assertEqual([p["slug"] for p in self.list_problems("&standalone=1")], [standalone.slug])
        self.assertEqual([p["slug"] for p in self.list_problems("&track=python")], ["sum-easy", "sum-hard", "sum-bonus"])
        self.assertEqual(self.list_problems("&track=algorithms"), [])

    def test_problem_list_lock_and_status_follow_the_user(self):
        self.assertTrue(all(p["course"]["locked"] for p in self.list_problems()))
        self.client.post("/api/learn/lessons/l1/read/")
        self.submit(self.req_easy)
        self.submit(self.req_hard, code="print(0)")
        rows = {p["slug"]: p for p in self.list_problems()}
        self.assertFalse(rows["sum-easy"]["course"]["locked"])
        self.assertEqual(rows["sum-easy"]["user_status"], "solved")
        self.assertEqual(rows["sum-hard"]["user_status"], "attempted")
        self.assertEqual(rows["sum-bonus"]["user_status"], "unsolved")
        self.client.force_authenticate(None)
        rows = {p["slug"]: p for p in self.list_problems()}
        self.assertTrue(rows["sum-easy"]["course"]["locked"])
        self.assertEqual(rows["sum-easy"]["user_status"], "unsolved")

    def test_problem_list_query_count_does_not_grow_with_problems(self):
        for i in range(30):
            p = stdio_problem(f"extra-{i}")
            LessonProblem.objects.create(lesson=self.l3, problem=p, order=10 + i, is_required=False)
        with self.assertNumQueries(6):
            self.list_problems()

    def test_next_lesson_unlocks_only_after_all_required_problems(self):
        self.client.post("/api/learn/lessons/l1/read/")
        self.client.post("/api/learn/lessons/l2/read/")
        self.assertEqual(self.submit(self.req_easy).data["status"], Submission.Status.ACCEPTED)
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 403)
        lesson = self.client.get("/api/learn/lessons/l2/").data
        self.assertEqual((lesson["required_solved"], lesson["required_total"]), (1, 2))

        wrong = self.submit(self.req_hard, code="print(0)")
        self.assertEqual(wrong.data["status"], Submission.Status.WRONG_ANSWER)
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 403)

        self.submit(self.req_hard)
        # bonus problem is not needed
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 200)
        self.assertTrue(UserLessonState.objects.get(user=self.student, lesson=self.l2).completed_at)

    def test_solving_before_reading_completes_on_read(self):
        self.client.post("/api/learn/lessons/l1/read/")
        self.submit(self.req_easy)
        self.submit(self.req_hard)
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 403)
        self.assertTrue(self.client.post("/api/learn/lessons/l2/read/").data["completed"])
        self.assertEqual(self.client.get("/api/learn/lessons/l3/").status_code, 200)

    def test_points_by_difficulty_awarded_once(self):
        self.client.post("/api/learn/lessons/l1/read/")
        self.submit(self.req_easy)
        self.submit(self.req_easy)
        self.submit(self.req_hard)
        self.submit(self.bonus)
        self.student.refresh_from_db()
        self.assertEqual(self.student.xp, 10 + 50 + 25)
        self.assertEqual(Solve.objects.filter(user=self.student).count(), 3)
        self.assertEqual(PointsLedger.objects.filter(user=self.student).count(), 3)
        res = self.client.get("/api/learn/me/points/")
        self.assertEqual(res.data["total"], 85)

    def test_completion_is_permanent_and_cannot_be_toggled(self):
        self.client.post("/api/learn/lessons/l1/read/")
        self.client.post("/api/learn/lessons/l1/read/")
        self.assertEqual(services.lesson_state(self.student, self.l1), services.COMPLETED)

    def test_second_track_requires_the_first(self):
        res = self.client.get("/api/learn/lessons/a1/")
        self.assertEqual(res.status_code, 403)
        self.assertEqual(res.data["required_track"], "python")
        tracks = {t["slug"]: t for t in self.client.get("/api/learn/tracks/").data}
        self.assertFalse(tracks["algorithms"]["is_unlocked"])
        for lesson in (self.l1, self.l2, self.l3):
            UserLessonState.objects.update_or_create(user=self.student, lesson=lesson, defaults={"read_at": "2026-01-01T00:00Z", "completed_at": "2026-01-01T00:00Z"})
        self.assertEqual(self.client.get("/api/learn/lessons/a1/").status_code, 200)

    def test_admin_bypasses_gating(self):
        admin = User.objects.create_user(username="adm", email="adm@x.uz", password="pw-123456!", role=User.Role.ADMIN)
        self.client.force_authenticate(admin)
        self.assertEqual(self.client.get("/api/learn/lessons/a1/").status_code, 200)
        self.assertEqual(self.client.get(f"/api/problems/{self.req_hard.slug}/").status_code, 200)

    def test_anonymous_sees_map_and_first_lesson_only(self):
        self.client.force_authenticate(None)
        self.assertEqual(self.client.get("/api/learn/tracks/").status_code, 200)
        self.assertEqual(self.client.get("/api/learn/lessons/l1/").status_code, 200)
        self.assertEqual(self.client.get("/api/learn/lessons/l2/").status_code, 403)


class ImportContentTests(APITestCase):
    def test_imports_the_whole_curriculum_idempotently(self):
        out = StringIO()
        call_command("import_content", stdout=out)
        self.assertEqual(Track.objects.count(), 2)
        self.assertEqual(Lesson.objects.filter(module__track__slug="python").count(), 40)
        self.assertEqual(Lesson.objects.filter(module__track__slug="algorithms").count(), 34)
        self.assertEqual(Track.objects.get(slug="algorithms").requires_track.slug, "python")
        first = Lesson.objects.get(slug="py-dastur-nima")
        self.assertIn("<h1>", first.body_html)
        self.assertNotIn("<script", first.body_html)
        versions = ProblemVersion.objects.count()

        out2 = StringIO()
        call_command("import_content", stdout=out2)
        self.assertIn("(0 changed)", out2.getvalue())
        self.assertIn("(0 new test versions)", out2.getvalue())
        self.assertEqual(ProblemVersion.objects.count(), versions)

    def test_content_root_exists(self):
        self.assertTrue((Path(default_content_root()) / "README.md").exists())


class ImportedPythonTrackTests(APITestCase):
    """End-to-end on the real curriculum: import, gate, solve, unlock."""

    @classmethod
    def setUpTestData(cls):
        call_command("import_content", stdout=StringIO())

    def test_every_python_lesson_has_three_required_problems(self):
        for lesson in Lesson.objects.filter(module__track__slug="python"):
            required = lesson.lesson_problems.filter(is_required=True).count()
            self.assertGreaterEqual(required, 3, lesson.slug)
            diffs = [lp.problem.difficulty for lp in lesson.lesson_problems.filter(is_required=True).order_by("order")]
            rank = {"Easy": 0, "Medium": 1, "Hard": 2}
            self.assertEqual(diffs, sorted(diffs, key=rank.get), f"{lesson.slug}: required problems must go easy -> hard")

    def test_algorithm_lessons_gate_on_codeforces_problems(self):
        lessons = Lesson.objects.filter(module__track__slug="algorithms")
        self.assertEqual(lessons.count(), 34)
        for lesson in lessons:
            req = lesson.lesson_problems.filter(is_required=True)
            self.assertEqual(req.count(), 3, lesson.slug)
            self.assertFalse(req.filter(external_problem__isnull=True).exists(), lesson.slug)
            self.assertEqual(set(req.values_list("external_problem__platform", flat=True)), {"codeforces"})
            self.assertFalse(lesson.lesson_problems.filter(is_required=False, external_problem__platform="codeforces").exists())

    def test_lesson_problems_are_published_stdio_with_samples(self):
        problems = Problem.objects.filter(lesson_links__lesson__module__track__slug="python").distinct()
        self.assertGreaterEqual(problems.count(), 120)
        for p in problems:
            v = p.versions.get(is_published=True)
            self.assertEqual(v.execution_mode, ProblemVersion.ExecutionMode.STANDARD_IO)
            self.assertTrue(v.reference_solution.strip(), p.slug)
            self.assertTrue(v.test_cases.exists(), p.slug)

    def test_import_never_overwrites_user_problems(self):
        user = User.objects.create_user(username="owner", email="o@x.uz", password="pw-123456!")
        Problem.objects.filter(slug="py-salom-dunyo").update(author=user)
        with self.assertRaises(Exception):
            call_command("import_content", stdout=StringIO())

    def test_student_walks_first_lessons(self):
        student = User.objects.create_user(username="walker", email="w@x.uz", password="pw-123456!")
        self.client.force_authenticate(student)
        lessons = services.ordered_lessons(Track.objects.get(slug="python"))
        first, second = lessons[0], lessons[1]
        self.assertEqual(self.client.get(f"/api/learn/lessons/{second.slug}/").status_code, 403)
        detail = self.client.get(f"/api/learn/lessons/{first.slug}/").data
        self.assertEqual(detail["required_total"], 3)
        self.assertFalse(self.client.post(f"/api/learn/lessons/{first.slug}/read/").data["completed"])
        with use_executor(LocalTestExecutor()):
            for item in detail["problems"]:
                v = Problem.objects.get(slug=item["slug"]).versions.get(is_published=True)
                res = self.client.post(f"/api/problems/{item['slug']}/submit/", {"code": v.reference_solution}, format="json")
                self.assertEqual(res.data["status"], Submission.Status.ACCEPTED, item["slug"])
        self.assertEqual(self.client.get(f"/api/learn/lessons/{second.slug}/").status_code, 200)
        student.refresh_from_db()
        self.assertEqual(student.xp, 30)


class ReferenceSolutionTests(APITestCase):
    """Every authored problem's reference solution must pass its own tests through the real grader."""

    def test_all_reference_solutions_accepted(self):
        from judge.grading import grade

        call_command("import_content", stdout=StringIO())
        failures = []
        with use_executor(LocalTestExecutor()):
            for p in Problem.objects.filter(lesson_links__isnull=False).distinct().order_by("slug"):
                v = p.versions.get(is_published=True)
                result = grade(v.reference_solution, "python3", p)
                if result["status"] != Submission.Status.ACCEPTED:
                    failures.append(f"{p.slug}: {result['status']} {result.get('error', '')[:200]}")
        self.assertEqual(failures, [])


class NeighborTests(APITestCase):
    def test_lesson_problems_go_required_then_bonus_and_point_to_next_lesson(self):
        track = Track.objects.create(slug="t", title="T")
        module = Module.objects.create(track=track, slug="m", title="M", order=1)
        author = User.objects.create_user(username="author", email="a@x.uz", password="pass12345")
        first = Lesson.objects.create(module=module, slug="l1", title="L1", order=1)
        Lesson.objects.create(module=module, slug="l2", title="L2", order=2)
        for slug, order, required in (("bonus", 0, False), ("a", 1, True), ("b", 2, True)):
            problem = Problem.objects.create(slug=slug, title_uz=slug, author=author, visibility=VisibilityStatus.PUBLIC)
            LessonProblem.objects.create(lesson=first, problem=problem, order=order, is_required=required)

        data = self.client.get("/api/problems/b/neighbors/").data
        self.assertEqual((data["previous"]["slug"], data["next"]["slug"]), ("a", "bonus"))
        self.assertEqual((data["index"], data["total"]), (2, 3))
        self.assertEqual(data["lesson"]["next_lesson"], {"slug": "l2", "title": "L2", "state": "locked"})
        self.assertEqual((data["lesson"]["required_solved"], data["lesson"]["required_total"]), (0, 2))
