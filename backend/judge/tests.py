import base64
import json
from datetime import timedelta
from unittest import mock

import httpx
from django.test import TestCase, override_settings
from django.utils import timezone

from core.models import Problem, ProblemVersion, Submission, TestCase as ProblemTestCase, User, VisibilityStatus

from . import executors
from .executors import ExecCase, RunResult, get_executor
from .judge0 import Judge0Error, Judge0Executor
from .tasks import enqueue_submission, locked_submission_query, process_submission, requeue_stale_submissions
from .testing import RecordingExecutor, use_executor


def b64(s):
    return base64.b64encode(s.encode()).decode()


class FakeJudge0:
    """Minimal Judge0 HTTP API: batch create + batch get."""

    def __init__(self, statuses):
        self.statuses = statuses  # list of dicts per submission
        self.created = []
        self.polls = 0

    def handler(self, request: httpx.Request):
        if request.method == "POST" and request.url.path == "/submissions/batch":
            body = json.loads(request.content)
            self.created.extend(body["submissions"])
            return httpx.Response(201, json=[{"token": f"t{i}"} for i in range(len(body["submissions"]))])
        if request.method == "GET" and request.url.path == "/submissions/batch":
            self.polls += 1
            tokens = request.url.params["tokens"].split(",")
            if self.polls == 1:
                return httpx.Response(200, json={"submissions": [{"token": t, "status": {"id": 2}} for t in tokens]})
            return httpx.Response(200, json={"submissions": [{"token": t, **self.statuses[int(t[1:])]} for t in tokens]})
        return httpx.Response(404)


class Judge0ExecutorTests(TestCase):
    def make(self, statuses):
        fake = FakeJudge0(statuses)
        ex = Judge0Executor("http://judge0:2358", auth_token="secret", timeout_s=5, transport=httpx.MockTransport(fake.handler))
        return ex, fake

    def test_maps_statuses_and_sends_limits(self):
        ex, fake = self.make([
            {"status": {"id": 3}, "stdout": b64("5\n"), "time": "0.01", "memory": 3000},
            {"status": {"id": 5}, "time": "1.0"},
            {"status": {"id": 6}, "compile_output": b64("SyntaxError")},
            {"status": {"id": 11}, "stderr": b64("ZeroDivisionError"), "memory": 2000},
            {"status": {"id": 9}, "stderr": b64(""), "memory": 262000},
            {"status": {"id": 13}, "message": b64("boom")},
        ])
        with mock.patch("judge.judge0.time.sleep"):
            results = ex.run("print(1)", "python3", [ExecCase(stdin="2 3", time_limit_ms=1500, memory_limit_mb=256)] * 6)
        self.assertEqual([r.status for r in results], [
            executors.OK, executors.TIME_LIMIT, executors.COMPILE_ERROR,
            executors.RUNTIME_ERROR, executors.MEMORY_LIMIT, executors.INTERNAL_ERROR,
        ])
        self.assertEqual(results[0].stdout, "5\n")
        self.assertEqual(results[2].stderr, "SyntaxError")
        sent = fake.created[0]
        self.assertEqual(sent["language_id"], 71)
        self.assertEqual(base64.b64decode(sent["stdin"]).decode(), "2 3")
        self.assertEqual(sent["cpu_time_limit"], 1.5)
        self.assertEqual(sent["memory_limit"], 256 * 1024)
        self.assertFalse(sent["enable_network"])

    def test_network_failure_is_transient(self):
        def boom(request):
            raise httpx.ConnectError("down")

        ex = Judge0Executor("http://judge0:2358", transport=httpx.MockTransport(boom))
        with self.assertRaises(Judge0Error):
            ex.run("print(1)", "python3", [ExecCase(stdin="")])

    def test_unsupported_language(self):
        ex, _ = self.make([])
        (r,) = ex.run("x", "brainfuck", [ExecCase(stdin="")])
        self.assertEqual(r.status, executors.COMPILE_ERROR)

    def test_rapidapi_key_sent_as_headers_and_not_leaked(self):
        seen = []

        def handler(request):
            seen.append(request.headers)
            return httpx.Response(429, json={"message": "Too many requests"})

        ex = Judge0Executor("https://judge0-ce.p.rapidapi.com", rapidapi_key="rk-123",
                            transport=httpx.MockTransport(handler))
        with self.assertRaises(Judge0Error) as ctx:
            ex.run("print(1)", "python3", [ExecCase(stdin="")])
        self.assertEqual(seen[0]["x-rapidapi-key"], "rk-123")
        self.assertEqual(seen[0]["x-rapidapi-host"], "judge0-ce.p.rapidapi.com")
        self.assertNotIn("x-auth-token", seen[0])
        self.assertNotIn("rk-123", str(ctx.exception))

    def test_per_process_limits_raise_memory_floor_for_jvm_and_node_only(self):
        def limits_sent(per_process):
            fake = FakeJudge0([{"status": {"id": 3}, "stdout": b64("ok")}])
            ex = Judge0Executor("http://judge0:2358", transport=httpx.MockTransport(fake.handler),
                                per_process_limits=per_process)
            with mock.patch("judge.judge0.time.sleep"):
                for lang in ("python3", "cpp", "java", "javascript"):
                    ex.run("x", lang, [ExecCase(stdin="", memory_limit_mb=256)])
            return [s["memory_limit"] for s in fake.created]

        self.assertEqual(limits_sent(False), [256 * 1024] * 4)
        self.assertEqual(limits_sent(True), [256 * 1024, 256 * 1024, 512 * 1024, 512 * 1024])

    def test_jvm_out_of_memory_is_memory_limit(self):
        ex, _ = self.make([{"status": {"id": 11}, "stderr": b64("Exception in thread \"main\" java.lang.OutOfMemoryError: Java heap space"), "memory": 1000}])
        with mock.patch("judge.judge0.time.sleep"):
            (r,) = ex.run("x", "java", [ExecCase(stdin="")])
        self.assertEqual(r.status, executors.MEMORY_LIMIT)

    @override_settings(ENABLE_CODE_EXECUTION=True, JUDGE0_URL="http://judge0:2358", JUDGE0_PER_PROCESS_LIMITS=True)
    def test_settings_pass_per_process_limits(self):
        self.assertTrue(get_executor().per_process_limits)

    @override_settings(ENABLE_CODE_EXECUTION=True, JUDGE0_URL="https://judge0-ce.p.rapidapi.com", JUDGE0_RAPIDAPI_KEY="rk-9")
    def test_settings_pass_rapidapi_key(self):
        ex = get_executor()
        self.assertEqual(ex.client.headers["x-rapidapi-key"], "rk-9")

    @override_settings(ENABLE_CODE_EXECUTION=True, JUDGE0_URL="http://judge0:2358")
    def test_settings_select_judge0(self):
        self.assertIsInstance(get_executor(), Judge0Executor)

    @override_settings(ENABLE_CODE_EXECUTION=True, JUDGE0_URL="")
    def test_no_url_means_disabled(self):
        self.assertIsInstance(get_executor(), executors.DisabledExecutor)


class LockedSubmissionQueryTests(TestCase):
    def test_locks_only_the_submission_row_for_postgresql(self):
        # Regression: FOR UPDATE over the nullable contest join failed on PostgreSQL
        # and left every live submission stuck in the queue.
        qs = locked_submission_query(1)
        self.assertTrue(qs.query.select_for_update)
        self.assertEqual(qs.query.select_for_update_of, ("self",))
        self.assertIn("contest", qs.query.select_related)


class FlakyExecutor(executors.Executor):
    def run(self, source, language, cases):
        raise Judge0Error("judge0 down")


class SubmissionPipelineTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="u", email="u@x.uz", password="pw-123456!")
        self.problem = Problem.objects.create(
            slug="echo", title_uz="E", title_en="E", statement_uz="s", statement_en="s",
            author=self.user, visibility=VisibilityStatus.PUBLIC,
        )
        v = ProblemVersion.objects.create(problem=self.problem, version_number=1, is_published=True,
                                          execution_mode="standard_io", checker_type="normalized")
        ProblemTestCase.objects.create(version=v, input_data="1", expected_output="1", is_sample=True, order=1)

    def new_sub(self, **kw):
        return Submission.objects.create(user=self.user, problem=self.problem, code="print(input())", **kw)

    def test_transient_failure_keeps_submission_pending_for_retry(self):
        sub = self.new_sub()
        with use_executor(FlakyExecutor()):
            with self.assertRaises(Judge0Error):
                process_submission(sub.id, raise_transient=True)
        sub.refresh_from_db()
        self.assertEqual(sub.status, Submission.Status.PENDING)

    def test_final_attempt_records_internal_error(self):
        sub = self.new_sub()
        with use_executor(FlakyExecutor()):
            process_submission(sub.id, raise_transient=False)
        sub.refresh_from_db()
        self.assertEqual(sub.status, Submission.Status.INTERNAL_ERROR)
        self.assertIsNotNone(sub.judged_at)

    def test_already_final_submission_is_not_regraded(self):
        sub = self.new_sub(status=Submission.Status.ACCEPTED)
        rec = RecordingExecutor()
        with use_executor(rec):
            process_submission(sub.id)
        self.assertEqual(rec.calls, [])

    def test_eager_enqueue_grades_immediately(self):
        sub = self.new_sub()
        with use_executor(RecordingExecutor(RunResult(status=executors.OK, stdout="1\n"))):
            enqueue_submission(sub.id)
        sub.refresh_from_db()
        self.assertEqual(sub.status, Submission.Status.ACCEPTED)

    @override_settings(CELERY_TASK_ALWAYS_EAGER=False)
    def test_broker_mode_defers_to_worker_after_commit(self):
        sub = self.new_sub()
        with mock.patch("judge.tasks.judge_submission_task.delay") as delay:
            with self.captureOnCommitCallbacks(execute=True):
                enqueue_submission(sub.id)
        delay.assert_called_once_with(sub.id)

    def test_requeue_stale(self):
        stale = self.new_sub(status=Submission.Status.RUNNING)
        Submission.objects.filter(id=stale.id).update(created_at=timezone.now() - timedelta(minutes=10))
        self.new_sub()  # fresh one is left alone
        with mock.patch("judge.tasks.judge_submission_task.delay") as delay:
            self.assertEqual(requeue_stale_submissions(), 1)
        delay.assert_called_once_with(stale.id)
        stale.refresh_from_db()
        self.assertEqual(stale.status, Submission.Status.PENDING)
