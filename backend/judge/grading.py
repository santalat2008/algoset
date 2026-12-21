"""Grading: the single path from source code to a verdict.

Test data comes only from ``TestCase`` rows of the problem's active version
(the published version, or the latest draft for authors). Time and memory
limits come from that version. Code is executed only by the configured
executor (Judge0); output comparison is plain string logic and runs here.
"""

import json
import logging

from django.utils import timezone

from core.models import Problem, ProblemVersion, Submission, TestCase, ValidationResult, ValidationRun

from . import executors
from .executors import ExecCase, ExecutionUnavailable, RunResult, SUPPORTED_LANGUAGES, TransientExecutorError, get_executor
from .harness import build_checker_program, build_program, checker_stdin

logger = logging.getLogger(__name__)

MAX_CODE_BYTES = 64 * 1024
MAX_STORED_OUTPUT = 5000

STATUS_BY_EXEC = {
    executors.TIME_LIMIT: Submission.Status.TIME_LIMIT,
    executors.MEMORY_LIMIT: Submission.Status.MEMORY_LIMIT,
    executors.RUNTIME_ERROR: Submission.Status.RUNTIME_ERROR,
    executors.COMPILE_ERROR: Submission.Status.COMPILATION_ERROR,
    executors.INTERNAL_ERROR: Submission.Status.INTERNAL_ERROR,
}


# ---------------------------------------------------------------------------
# Versions and test data
# ---------------------------------------------------------------------------

def active_version(problem: Problem) -> ProblemVersion | None:
    return problem.versions.filter(is_published=True).first() or problem.versions.first()


def version_cases(version: ProblemVersion | None, samples_only: bool = False) -> list[TestCase]:
    if version is None:
        return []
    qs = version.test_cases.all().order_by("order", "id")
    if samples_only:
        qs = qs.filter(is_sample=True)
    return list(qs)


def case_dicts(version: ProblemVersion | None, samples: bool) -> list[dict]:
    """Public representation of sample (or hidden) cases for the API."""
    if version is None:
        return []
    out = []
    for tc in version.test_cases.filter(is_sample=samples).order_by("order", "id"):
        item = {"input": tc.input_data, "output": tc.expected_output}
        if tc.explanation:
            item["explanation"] = tc.explanation
        out.append(item)
    return out


def _settings_of(version: ProblemVersion | None) -> dict:
    if version is None:
        return {
            "mode": ProblemVersion.ExecutionMode.STANDARD_IO,
            "fn": None,
            "checker": ProblemVersion.CheckerType.NORMALIZED,
            "tol": 1e-6,
            "custom": "",
            "tl": 2000,
            "ml": 256,
        }
    sig = version.function_signature if isinstance(version.function_signature, dict) else {}
    return {
        "mode": version.execution_mode,
        "fn": sig.get("name"),
        "checker": version.checker_type,
        "tol": version.float_tolerance,
        "custom": version.custom_checker_code,
        "tl": version.time_limit_ms,
        "ml": version.memory_limit_mb,
    }


# ---------------------------------------------------------------------------
# Output comparison (pure string logic, no code execution)
# ---------------------------------------------------------------------------

def _deep_compare(act, exp, tol=1e-6) -> bool:
    if isinstance(act, bool) or isinstance(exp, bool):
        return act == exp
    if isinstance(act, (int, float)) and isinstance(exp, (int, float)):
        diff = abs(float(act) - float(exp))
        return diff <= tol or diff <= tol * abs(float(exp))
    if isinstance(act, list) and isinstance(exp, list):
        return len(act) == len(exp) and all(_deep_compare(a, e, tol) for a, e in zip(act, exp))
    if isinstance(act, dict) and isinstance(exp, dict):
        return set(act) == set(exp) and all(_deep_compare(act[k], exp[k], tol) for k in exp)
    return str(act).strip() == str(exp).strip()


def compare_outputs(actual: str, expected: str, checker_type: str = "exact", float_tolerance: float = 1e-6) -> tuple[bool, str]:
    act = (actual or "").strip()
    exp = (expected or "").strip()

    if checker_type == "normalized":
        if act.split() == exp.split():
            return True, "Mos keldi"
        return False, f"Kutilgan: '{exp[:200]}', Olingan: '{act[:200]}'"

    if checker_type == "float_tolerance":
        a_tok, e_tok = act.split(), exp.split()
        if len(a_tok) != len(e_tok):
            return False, f"Sonlar miqdori mos kelmadi: kutilgan {len(e_tok)} ta, olingan {len(a_tok)} ta"
        for a, e in zip(a_tok, e_tok):
            try:
                diff = abs(float(a) - float(e))
                if diff > float_tolerance and diff > float_tolerance * abs(float(e)):
                    return False, f"Xatolik chegarasi oshdi: {e} o'rniga {a} (farq: {diff})"
            except ValueError:
                if a != e:
                    return False, f"Satrlar mos kelmadi: '{e}' != '{a}'"
        return True, "Mos keldi"

    if checker_type == "type_aware":
        try:
            if _deep_compare(json.loads(act), json.loads(exp), float_tolerance):
                return True, "Mos keldi"
            return False, f"Tuzilma mos kelmadi: kutilgan {exp[:200]}, olingan {act[:200]}"
        except (ValueError, TypeError):
            if act.split() == exp.split():
                return True, "Mos keldi"
            return False, f"Kutilgan: '{exp[:200]}', Olingan: '{act[:200]}'"

    # "exact" (and the fallback for "custom" without checker code)
    if act == exp:
        return True, "Mos keldi"
    return False, f"Kutilgan: '{exp[:200]}', Olingan: '{act[:200]}'"


def _custom_check(checker_code: str, items: list[tuple[str, str, str]], tl_ms: int) -> list[tuple[bool, str]]:
    """Run the author's checker in the sandbox for each (input, expected, actual)."""
    program = build_checker_program(checker_code)
    cases = [ExecCase(stdin=checker_stdin(i, e, a), time_limit_ms=max(tl_ms, 2000)) for i, e, a in items]
    results = get_executor().run(program, "python3", cases)
    out = []
    for r in results:
        if r.status != executors.OK:
            out.append((False, f"Tekshiruvchi xatosi (checker error): {(r.stderr or r.message)[:200]}"))
            continue
        try:
            obj = json.loads(r.stdout.strip())
            out.append((bool(obj.get("ok")), str(obj.get("msg", ""))))
        except ValueError:
            out.append((False, f"Tekshiruvchidan noto'g'ri javob formati: {r.stdout[:100]}"))
    return out


def _judge_outputs(cfg: dict, cases: list[TestCase], results: list[RunResult]) -> list[tuple[bool, str]]:
    """Compare executor results with expected outputs, in order."""
    verdicts: list[tuple[bool, str] | None] = [None] * len(cases)
    custom_items, custom_idx = [], []
    for i, (tc, r) in enumerate(zip(cases, results)):
        if r.status != executors.OK:
            continue
        if cfg["checker"] == ProblemVersion.CheckerType.CUSTOM and (cfg["custom"] or "").strip():
            custom_items.append((tc.input_data, tc.expected_output, r.stdout))
            custom_idx.append(i)
        else:
            verdicts[i] = compare_outputs(r.stdout, tc.expected_output, cfg["checker"], cfg["tol"])
    if custom_items:
        for i, v in zip(custom_idx, _custom_check(cfg["custom"], custom_items, cfg["tl"])):
            verdicts[i] = v
    return verdicts


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def language_error(language: str, problem: Problem | None) -> str:
    cfg = _settings_of(active_version(problem) if problem else None)
    if language not in SUPPORTED_LANGUAGES:
        return f"'{language}' dasturlash tili qo'llab-quvvatlanmaydi."
    if cfg["mode"] == ProblemVersion.ExecutionMode.FUNCTION and language != "python3":
        return f"'{language}' tili bu masalada ishlamaydi: funksiya ko'rinishidagi masalalar faqat Python 3 da yechiladi."
    return ""


def _error_result(status: str, message: str, total: int) -> dict:
    return {
        "status": status,
        "passed": 0,
        "total": total,
        "runtime_ms": 0,
        "error": message,
        "stderr": message,
        "actual_output": "",
        "expected_output": "",
        "cases": [],
    }


def _preflight(code: str, language: str, problem: Problem | None, total: int) -> dict | None:
    if len(code.encode("utf-8")) > MAX_CODE_BYTES:
        return _error_result(Submission.Status.RUNTIME_ERROR, "Kod hajmi ruxsat etilgan chegaradan oshdi (max 64 KB).", total)
    err = language_error(language, problem)
    if err:
        return _error_result(Submission.Status.RUNTIME_ERROR, err, total)
    return None


def grade(code: str, language: str, problem: Problem, samples_only: bool = False, raise_transient: bool = False) -> dict:
    """Run ``code`` against the active version's test cases and return a verdict dict."""
    version = active_version(problem)
    cfg = _settings_of(version)
    cases = version_cases(version, samples_only=samples_only)
    total = len(cases)

    bad = _preflight(code, language, problem, total)
    if bad:
        return bad
    if total == 0:
        return _error_result(Submission.Status.INTERNAL_ERROR, "Bu masalada hali testlar yo'q.", 0)

    program = build_program(code, language, cfg["mode"], cfg["fn"])
    exec_cases = [
        ExecCase(stdin=tc.input_data, time_limit_ms=tc.time_limit_override_ms or cfg["tl"], memory_limit_mb=cfg["ml"])
        for tc in cases
    ]
    try:
        results = get_executor().run(program, language, exec_cases)
    except ExecutionUnavailable as exc:
        return _error_result(Submission.Status.INTERNAL_ERROR, str(exc), total)
    except TransientExecutorError:
        if raise_transient:
            raise
        logger.exception("Sandbox temporarily unavailable while grading %s", problem.slug)
        return _error_result(Submission.Status.INTERNAL_ERROR, "Tekshiruv tizimi vaqtincha band. Birozdan so'ng qayta urinib ko'ring.", total)
    except Exception:  # noqa: BLE001 - sandbox/network failure must not crash the request or worker
        logger.exception("Executor failure while grading %s", problem.slug)
        return _error_result(Submission.Status.INTERNAL_ERROR, "Tekshiruv tizimida vaqtinchalik xatolik. Birozdan so'ng qayta urinib ko'ring.", total)

    verdicts = _judge_outputs(cfg, cases, results)
    passed = 0
    runtime = 0
    case_reports = []
    for idx, (tc, r, verdict) in enumerate(zip(cases, results, verdicts), start=1):
        runtime = max(runtime, r.time_ms)
        visible = tc.is_sample or samples_only
        report = {"case": idx, "input": tc.input_data if visible else "", "output": r.stdout[:MAX_STORED_OUTPUT] if visible else "", "expected": tc.expected_output if visible else ""}
        if r.status != executors.OK:
            status = STATUS_BY_EXEC.get(r.status, Submission.Status.INTERNAL_ERROR)
            msg = f"#{idx}-test: " + ((r.stderr or r.message or status)[:300])
            report["status"] = "Failed"
            case_reports.append(report)
            return {**_error_result(status, msg, total), "passed": passed, "runtime_ms": runtime, "cases": case_reports,
                    "actual_output": report["output"], "expected_output": report["expected"]}
        ok, msg = verdict
        if not ok:
            report["status"] = "Failed"
            case_reports.append(report)
            return {**_error_result(Submission.Status.WRONG_ANSWER, f"#{idx}-test: {msg}", total), "passed": passed,
                    "runtime_ms": runtime, "cases": case_reports, "actual_output": report["output"],
                    "expected_output": report["expected"], "stderr": ""}
        passed += 1
        report["status"] = "Passed"
        case_reports.append(report)

    return {
        "status": Submission.Status.ACCEPTED,
        "passed": passed,
        "total": total,
        "runtime_ms": runtime,
        "error": "",
        "stderr": "",
        "actual_output": case_reports[-1]["output"] if case_reports else "",
        "expected_output": case_reports[-1]["expected"] if case_reports else "",
        "cases": case_reports,
    }


def run_custom_input(code: str, language: str, problem: Problem, custom_input: str) -> dict:
    version = active_version(problem)
    cfg = _settings_of(version)
    bad = _preflight(code, language, problem, 1)
    if bad:
        return bad
    program = build_program(code, language, cfg["mode"], cfg["fn"])
    try:
        (r,) = get_executor().run(program, language, [ExecCase(stdin=str(custom_input), time_limit_ms=cfg["tl"], memory_limit_mb=cfg["ml"])])
    except ExecutionUnavailable as exc:
        return _error_result(Submission.Status.INTERNAL_ERROR, str(exc), 1)
    except Exception:  # noqa: BLE001
        logger.exception("Executor failure on custom run for %s", problem.slug)
        return _error_result(Submission.Status.INTERNAL_ERROR, "Tekshiruv tizimida vaqtinchalik xatolik.", 1)
    if r.status != executors.OK:
        status = STATUS_BY_EXEC.get(r.status, Submission.Status.INTERNAL_ERROR)
        res = _error_result(status, (r.stderr or r.message or status)[:300], 1)
        res["actual_output"] = r.stdout[:MAX_STORED_OUTPUT]
        res["runtime_ms"] = r.time_ms
        return res
    out = r.stdout[:MAX_STORED_OUTPUT].strip()
    return {
        "status": Submission.Status.ACCEPTED,
        "passed": 1,
        "total": 1,
        "runtime_ms": r.time_ms,
        "error": "",
        "stderr": r.stderr[:1000],
        "actual_output": out,
        "expected_output": "",
        "cases": [{"input": custom_input, "output": out}],
    }


def judge_submission(submission: Submission, raise_transient: bool = False) -> Submission:
    """Grade a stored submission and persist the verdict."""
    result = grade(submission.code, submission.language, submission.problem, raise_transient=raise_transient)
    submission.status = result["status"]
    submission.passed_cases = result["passed"]
    submission.total_cases = result["total"]
    submission.runtime_ms = result.get("runtime_ms", 0)
    submission.error_output = (result.get("error") or "")[:2000]
    submission.judged_at = timezone.now()
    submission.save(update_fields=["status", "passed_cases", "total_cases", "runtime_ms", "error_output", "judged_at"])
    return submission


# ---------------------------------------------------------------------------
# Author tooling (validation and output generation)
# ---------------------------------------------------------------------------

def validate_problem_version(version: ProblemVersion, reference_code: str | None = None, wrong_code: str | None = None, user=None) -> ValidationRun:
    ref_code = reference_code or version.reference_solution
    cases = version_cases(version)
    run = ValidationRun.objects.create(
        version=version,
        initiated_by=user,
        reference_solution=ref_code or "",
        status=ValidationRun.Status.RUNNING,
        total_cases=len(cases),
    )

    def fail(summary: str) -> ValidationRun:
        run.status = ValidationRun.Status.FAILED
        run.summary = summary
        run.completed_at = timezone.now()
        run.save()
        return run

    if not ref_code or not ref_code.strip():
        return fail("Referens yechim kodi kiritilmagan. Validatsiyadan oldin to'g'ri yechim kiriting.")
    if not cases:
        return fail("Validatsiya qilish uchun kamida bitta test kerak.")
    py_starter = version.starter_templates.get("python3") if isinstance(version.starter_templates, dict) else ""
    for label, src in (("Boshlang'ich kod", py_starter), ("Referens yechim", ref_code), ("Custom tekshiruvchi", version.custom_checker_code)):
        if src and src.strip():
            try:
                compile(src, "<check>", "exec")  # syntax check only, never executed here
            except SyntaxError as exc:
                if label == "Boshlang'ich kod":
                    run.starter_code_valid = False
                if label == "Custom tekshiruvchi":
                    run.checker_valid = False
                return fail(f"{label}da sintaktik xatolik: {exc.msg} ({exc.lineno}-qator)")

    cfg = _settings_of(version)
    program = build_program(ref_code, version.reference_language or "python3", cfg["mode"], cfg["fn"])
    exec_cases = [ExecCase(stdin=tc.input_data, time_limit_ms=tc.time_limit_override_ms or cfg["tl"], memory_limit_mb=cfg["ml"]) for tc in cases]
    try:
        results = get_executor().run(program, version.reference_language or "python3", exec_cases)
    except ExecutionUnavailable as exc:
        return fail(str(exc))

    verdicts = _judge_outputs(cfg, cases, results)
    passed = 0
    for tc, r, verdict in zip(cases, results, verdicts):
        if r.status == executors.TIME_LIMIT:
            status, err = "Time Limit Exceeded", f"Vaqt chegarasidan oshdi ({(tc.time_limit_override_ms or cfg['tl']) / 1000}s)"
        elif r.status != executors.OK:
            status, err = "Runtime Error", (r.stderr or r.message)[:300]
        elif verdict[0]:
            status, err = "Passed", ""
            passed += 1
        else:
            status, err = "Wrong Answer", verdict[1]
        ValidationResult.objects.create(
            run=run, test_case=tc, case_order=tc.order, is_sample=tc.is_sample, status=status,
            runtime_ms=r.time_ms, actual_output=r.stdout[:MAX_STORED_OUTPUT],
            expected_output=tc.expected_output[:MAX_STORED_OUTPUT], error_message=err[:1000],
        )

    run.passed_cases = passed
    if passed != len(cases):
        return fail(f"{len(cases)} ta testdan {passed} tasi o'tdi. {len(cases) - passed} ta testda xatolik bor.")

    if wrong_code and wrong_code.strip():
        w_program = build_program(wrong_code, "python3", cfg["mode"], cfg["fn"])
        w_results = get_executor().run(w_program, "python3", exec_cases)
        w_verdicts = _judge_outputs(cfg, cases, w_results)
        if all(r.status == executors.OK and v and v[0] for r, v in zip(w_results, w_verdicts)):
            return fail("Salbiy test xatoligi: xato deb berilgan yechim barcha testlardan o'tib ketdi.")

    run.status = ValidationRun.Status.PASSED
    run.summary = f"Barcha {passed}/{len(cases)} ta test muvaffaqiyatli tekshirildi. Masala nashrga tayyor!"
    run.completed_at = timezone.now()
    run.save()
    version.status = ProblemVersion.Status.READY_FOR_REVIEW
    version.save(update_fields=["status"])
    return run


def generate_testcase_outputs(version: ProblemVersion, reference_code: str | None = None) -> list[dict]:
    ref_code = reference_code or version.reference_solution
    if not ref_code or not ref_code.strip():
        raise ValueError("Referens yechim kodi bo'sh bo'lishi mumkin emas.")
    cfg = _settings_of(version)
    cases = version_cases(version)
    program = build_program(ref_code, version.reference_language or "python3", cfg["mode"], cfg["fn"])
    exec_cases = [ExecCase(stdin=tc.input_data, time_limit_ms=tc.time_limit_override_ms or cfg["tl"], memory_limit_mb=cfg["ml"]) for tc in cases]
    try:
        results = get_executor().run(program, version.reference_language or "python3", exec_cases)
    except ExecutionUnavailable as exc:
        raise ValueError(str(exc)) from exc
    out = []
    for tc, r in zip(cases, results):
        if r.status == executors.OK:
            tc.expected_output = r.stdout.strip()
            tc.save(update_fields=["expected_output"])
            out.append({"id": tc.id, "order": tc.order, "output": tc.expected_output, "success": True})
        else:
            out.append({"id": tc.id, "order": tc.order, "error": (r.stderr or r.message or "Execution failed")[:200], "success": False})
    return out
