"""Judge0 executor (https://github.com/judge0/judge0, self-hosted).

User programs run inside Judge0's isolate sandboxes: no network, CPU/wall
time limits, memory limit, process limit and a throwaway filesystem. This
module only talks HTTP to Judge0; it never executes code itself.
"""

import base64
import logging
import time

import httpx
from django.conf import settings

from . import executors
from .executors import ExecCase, Executor, RunResult

logger = logging.getLogger(__name__)

DEFAULT_LANGUAGE_IDS = {
    "python3": 71,      # Python 3.8.1
    "cpp": 54,          # C++ (GCC 9.2.0)
    "java": 62,         # Java (OpenJDK 13.0.1)
    "javascript": 63,   # JavaScript (Node.js 12.14.0)
}

# Judge0 status ids
IN_QUEUE, PROCESSING = 1, 2
ACCEPTED, WRONG_ANSWER, TLE, COMPILE_ERROR = 3, 4, 5, 6
RUNTIME_IDS = {7, 8, 9, 10, 11, 12}   # SIGSEGV, SIGXFSZ, SIGFPE, SIGABRT, NZEC, Other
INTERNAL_IDS = {13, 14}               # Internal Error, Exec Format Error

BATCH_SIZE = 20

# With Judge0's per-process limits (no cgroups; docker-compose.judge0.yml) memory_limit
# caps address space, not resident memory. The JVM and V8 cannot start below this;
# their real usage is capped by the heap flags in judge0/seeds.rb instead.
ADDRESS_SPACE_FLOOR_KB = {"java": 512 * 1024, "javascript": 512 * 1024}

OUT_OF_MEMORY_MARKERS = ("MemoryError", "java.lang.OutOfMemoryError", "heap out of memory", "std::bad_alloc")


class Judge0Error(executors.TransientExecutorError):
    """Judge0 could not be reached or did not finish in time (retryable)."""


def _b64(text: str) -> str:
    return base64.b64encode((text or "").encode("utf-8")).decode("ascii")


def _unb64(value) -> str:
    if not value:
        return ""
    return base64.b64decode(value).decode("utf-8", errors="replace")


class Judge0Executor(Executor):
    name = "judge0"

    def __init__(self, base_url: str, auth_token: str = "", timeout_s: int = 60, language_ids: dict | None = None,
                 transport=None, rapidapi_key: str = "", per_process_limits: bool = False):
        self.base_url = base_url.rstrip("/")
        self.per_process_limits = per_process_limits
        self.timeout_s = timeout_s
        self.language_ids = {**DEFAULT_LANGUAGE_IDS, **(language_ids or {})}
        headers = {"Content-Type": "application/json"}
        if auth_token:
            headers["X-Auth-Token"] = auth_token  # self-hosted Judge0 (AUTHN_TOKEN)
        if rapidapi_key:
            # Hosted Judge0 CE on RapidAPI, e.g. JUDGE0_URL=https://judge0-ce.p.rapidapi.com
            headers["X-RapidAPI-Key"] = rapidapi_key
            headers["X-RapidAPI-Host"] = httpx.URL(self.base_url).host
        self.client = httpx.Client(base_url=self.base_url, headers=headers, timeout=15.0, transport=transport)

    @classmethod
    def from_settings(cls) -> "Judge0Executor":
        return cls(
            settings.JUDGE0_URL,
            auth_token=getattr(settings, "JUDGE0_AUTH_TOKEN", ""),
            timeout_s=getattr(settings, "JUDGE0_TIMEOUT_SECONDS", 60),
            language_ids=getattr(settings, "JUDGE0_LANGUAGE_IDS", None),
            rapidapi_key=getattr(settings, "JUDGE0_RAPIDAPI_KEY", ""),
            per_process_limits=getattr(settings, "JUDGE0_PER_PROCESS_LIMITS", False),
        )

    # ------------------------------------------------------------------
    def run(self, source: str, language: str, cases: list[ExecCase]) -> list[RunResult]:
        if language not in self.language_ids:
            return [RunResult(status=executors.COMPILE_ERROR, message=f"Unsupported language: {language}") for _ in cases]
        results: list[RunResult] = []
        for start in range(0, len(cases), BATCH_SIZE):
            chunk = cases[start:start + BATCH_SIZE]
            tokens = self._create(source, self.language_ids[language], chunk, language)
            results.extend(self._wait(tokens, chunk))
        return results

    def _memory_limit_kb(self, case: ExecCase, language: str) -> int:
        limit = int(case.memory_limit_mb * 1024)
        if self.per_process_limits:
            limit = max(limit, ADDRESS_SPACE_FLOOR_KB.get(language, 0))
        return limit

    def _create(self, source: str, language_id: int, cases: list[ExecCase], language: str = "") -> list[str]:
        payload = {"submissions": [
            {
                "source_code": _b64(source),
                "language_id": language_id,
                "stdin": _b64(c.stdin),
                "cpu_time_limit": max(0.1, c.time_limit_ms / 1000.0),
                "wall_time_limit": max(1.0, c.time_limit_ms / 1000.0 * 3),
                "memory_limit": self._memory_limit_kb(c, language),
                "max_processes_and_or_threads": 32,
                "enable_network": False,
            }
            for c in cases
        ]}
        try:
            resp = self.client.post("/submissions/batch", params={"base64_encoded": "true"}, json=payload)
            resp.raise_for_status()
        except httpx.HTTPError as exc:
            raise Judge0Error(f"Judge0 submit failed: {exc}") from exc
        items = resp.json()
        tokens = [i.get("token") for i in items]
        if not all(tokens):
            raise Judge0Error(f"Judge0 rejected submissions: {items}")
        return tokens

    def _wait(self, tokens: list[str], cases: list[ExecCase]) -> list[RunResult]:
        deadline = time.monotonic() + self.timeout_s
        delay = 0.25
        while True:
            try:
                resp = self.client.get(
                    "/submissions/batch",
                    params={"tokens": ",".join(tokens), "base64_encoded": "true",
                            "fields": "token,status,stdout,stderr,compile_output,message,time,memory"},
                )
                resp.raise_for_status()
            except httpx.HTTPError as exc:
                raise Judge0Error(f"Judge0 poll failed: {exc}") from exc
            subs = resp.json().get("submissions", [])
            if subs and all((s.get("status") or {}).get("id", 0) > PROCESSING for s in subs):
                by_token = {s["token"]: s for s in subs}
                return [self._to_result(by_token[t], c) for t, c in zip(tokens, cases)]
            if time.monotonic() > deadline:
                raise Judge0Error("Judge0 did not finish in time")
            time.sleep(delay)
            delay = min(delay * 1.5, 1.0)

    @staticmethod
    def _to_result(sub: dict, case: ExecCase) -> RunResult:
        sid = (sub.get("status") or {}).get("id", 13)
        stdout = _unb64(sub.get("stdout"))
        stderr = _unb64(sub.get("stderr"))
        compile_out = _unb64(sub.get("compile_output"))
        message = _unb64(sub.get("message"))
        time_ms = int(float(sub.get("time") or 0) * 1000)
        memory_kb = int(sub.get("memory") or 0)
        if sid in (ACCEPTED, WRONG_ANSWER):
            status = executors.OK
        elif sid == TLE:
            status = executors.TIME_LIMIT
        elif sid == COMPILE_ERROR:
            status = executors.COMPILE_ERROR
            stderr = compile_out or stderr
        elif sid in RUNTIME_IDS:
            near_limit = memory_kb >= int(case.memory_limit_mb * 1024 * 0.95)
            out_of_memory = any(m in stderr for m in OUT_OF_MEMORY_MARKERS)
            status = executors.MEMORY_LIMIT if near_limit or out_of_memory else executors.RUNTIME_ERROR
        else:
            status = executors.INTERNAL_ERROR
            logger.error("Judge0 internal error: %s", message or sub)
        return RunResult(status=status, stdout=stdout, stderr=stderr, time_ms=time_ms, memory_kb=memory_kb, message=message)
