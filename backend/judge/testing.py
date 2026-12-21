"""Test-only executor.

``LocalTestExecutor`` runs trusted test fixtures with the local interpreter so
the grading pipeline can be exercised without a Judge0 instance. It is never
selected by settings; tests must opt in with ``use_executor``.
"""

import os
import subprocess
import sys
import tempfile
import time
from contextlib import contextmanager

from . import executors
from .executors import ExecCase, Executor, RunResult


class LocalTestExecutor(Executor):
    name = "local-test"

    def __init__(self):
        self.calls = []

    def run(self, source, language, cases):
        self.calls.append((source, language, list(cases)))
        if language != "python3":
            return [RunResult(status=executors.COMPILE_ERROR, message="local test executor runs python3 only") for _ in cases]
        with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as tmp:
            tmp.write(source)
            path = tmp.name
        try:
            return [self._one(path, case) for case in cases]
        finally:
            os.remove(path)

    def _one(self, path: str, case: ExecCase) -> RunResult:
        start = time.monotonic()
        try:
            proc = subprocess.run(
                [sys.executable, "-I", path],
                input=case.stdin,
                text=True,
                encoding="utf-8",
                capture_output=True,
                timeout=case.time_limit_ms / 1000.0,
            )
        except subprocess.TimeoutExpired:
            return RunResult(status=executors.TIME_LIMIT, time_ms=case.time_limit_ms)
        elapsed = int((time.monotonic() - start) * 1000)
        if proc.returncode != 0:
            return RunResult(status=executors.RUNTIME_ERROR, stdout=proc.stdout, stderr=proc.stderr, time_ms=elapsed)
        return RunResult(status=executors.OK, stdout=proc.stdout, stderr=proc.stderr, time_ms=elapsed)


class RecordingExecutor(Executor):
    """Returns canned results; records what would have been executed."""

    name = "recording"

    def __init__(self, result: RunResult | None = None):
        self.result = result or RunResult(status=executors.OK, stdout="")
        self.calls = []

    def run(self, source, language, cases):
        self.calls.append((source, language, list(cases)))
        return [self.result for _ in cases]


@contextmanager
def use_executor(executor: Executor):
    previous = executors._override
    executors.set_executor_override(executor)
    try:
        yield executor
    finally:
        executors.set_executor_override(previous)
