"""Execution backends.

Production code never runs user programs inside the web or worker process.
The only real backend is Judge0 (see ``judge0.py``), which executes code in
isolate sandboxes with CPU, memory, process and network limits.

When Judge0 is not configured (or ``ENABLE_CODE_EXECUTION`` is off) the
``DisabledExecutor`` is used and every run reports that execution is
unavailable. Tests swap in ``judge.testing.LocalTestExecutor`` explicitly.
"""

from dataclasses import dataclass, field

from django.conf import settings

OK = "ok"
TIME_LIMIT = "time_limit"
MEMORY_LIMIT = "memory_limit"
RUNTIME_ERROR = "runtime_error"
COMPILE_ERROR = "compile_error"
INTERNAL_ERROR = "internal_error"

# Language codes used by Algo Set. The executor maps them to sandbox ids.
SUPPORTED_LANGUAGES = ("python3", "cpp", "java", "javascript")

EXECUTION_DISABLED_MESSAGE = (
    "Kod ijrosi hozircha o'chirilgan: xavfsiz sandbox (Judge0) sozlanmagan. "
    "(Code execution is disabled until the Judge0 sandbox is configured.)"
)


class ExecutionUnavailable(Exception):
    """Raised when no sandbox is available to run code."""


class TransientExecutorError(Exception):
    """The sandbox failed temporarily (network, timeout). The job may be retried."""


@dataclass
class ExecCase:
    stdin: str
    time_limit_ms: int = 2000
    memory_limit_mb: int = 256


@dataclass
class RunResult:
    status: str
    stdout: str = ""
    stderr: str = ""
    time_ms: int = 0
    memory_kb: int = 0
    message: str = ""
    extra: dict = field(default_factory=dict)


class Executor:
    name = "base"

    def run(self, source: str, language: str, cases: list[ExecCase]) -> list[RunResult]:
        raise NotImplementedError


class DisabledExecutor(Executor):
    name = "disabled"

    def run(self, source, language, cases):
        raise ExecutionUnavailable(EXECUTION_DISABLED_MESSAGE)


_override: Executor | None = None


def set_executor_override(executor: Executor | None) -> None:
    """Used by tests (``judge.testing.use_executor``) to inject a backend."""
    global _override
    _override = executor


def get_executor() -> Executor:
    if _override is not None:
        return _override
    if not getattr(settings, "ENABLE_CODE_EXECUTION", False):
        return DisabledExecutor()
    if getattr(settings, "JUDGE0_URL", ""):
        from .judge0 import Judge0Executor

        return Judge0Executor.from_settings()
    return DisabledExecutor()
