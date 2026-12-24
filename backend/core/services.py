import json
import logging
import os
import zipfile
from datetime import timedelta

from django.conf import settings
from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode
from django.db import transaction
from django.db.models import F
from django.utils import timezone

from .models import (
    User,
    Contest,
    ContestParticipation,
    Submission,
    Problem,
    ProblemVersion,
    TestCase,
    TestGroup,
    ValidationRun,
    VisibilityStatus,
)

TYPE_MAP_CPP = {
    "int": "int",
    "float": "double",
    "str": "string",
    "bool": "bool",
    "list[int]": "vector<int>",
    "list[float]": "vector<double>",
    "list[str]": "vector<string>",
    "list[bool]": "vector<bool>",
    "list[list[int]]": "vector<vector<int>>",
    "dict": "unordered_map<string, int>",
    "None": "void",
}

TYPE_MAP_JAVA = {
    "int": "int",
    "float": "double",
    "str": "String",
    "bool": "boolean",
    "list[int]": "int[]",
    "list[float]": "double[]",
    "list[str]": "String[]",
    "list[bool]": "boolean[]",
    "list[list[int]]": "int[][]",
    "dict": "Map<String, Object>",
    "None": "void",
}


logger = logging.getLogger(__name__)


def send_verification_email(user: User) -> bool:
    frontend_url = getattr(settings, "FRONTEND_URL", "https://algoset.study")
    verify_url = f"{frontend_url}/verify-email?token={user.verification_token}"
    subject = "Verify your AlgoSet account"
    message = (
        f"Salom {user.username}!\n\n"
        f"Welcome to AlgoSet. Please verify your email using this token: {user.verification_token}\n"
        f"Or click: {verify_url}"
    )
    try:
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
        return True
    except Exception as e:
        logger.error(f"Failed to send verification email to {user.email}: {e}")
        return False


def send_password_reset_email(user: User) -> bool:
    frontend_url = getattr(settings, "FRONTEND_URL", "https://algoset.study")
    uid = urlsafe_base64_encode(force_bytes(user.pk))
    token = default_token_generator.make_token(user)
    reset_url = f"{frontend_url}/reset-password?uid={uid}&token={token}"
    message = (
        f"Salom {user.username}!\n\n"
        f"AlgoSet hisobingiz uchun parolni tiklash so'raldi.\n"
        f"Foydalanuvchi nomingiz: {user.username}\n\n"
        f"Yangi parol o'rnatish uchun havolani oching (1 soat amal qiladi):\n{reset_url}\n\n"
        f"Agar buni siz so'ramagan bo'lsangiz, bu xatga e'tibor bermang."
    )
    try:
        send_mail("AlgoSet: parolni tiklash", message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
        return True
    except Exception as e:
        logger.error(f"Failed to send password reset email to user {user.pk}: {e}")
        return False


def record_user_activity(user: User):
    """Update the daily streak. Points are awarded only by learning.services (once per problem)."""
    today = timezone.localdate()
    if user.last_active_date is None:
        user.streak_days = 1
    elif user.last_active_date == today - timedelta(days=1):
        user.streak_days += 1
    elif user.last_active_date < today - timedelta(days=1):
        user.streak_days = 1
    user.last_active_date = today
    user.save(update_fields=["streak_days", "last_active_date"])


def generate_starter_templates(execution_mode: str, signature: dict = None) -> dict:
    if execution_mode == ProblemVersion.ExecutionMode.STANDARD_IO:
        return {
            "python3": "import sys\n\ndef solve():\n    input_data = sys.stdin.read().split()\n    if not input_data:\n        return\n    # TODO: Yechimni yozing\n\nif __name__ == '__main__':\n    solve()\n",
            "cpp": "#include <iostream>\nusing namespace std;\n\nint main() {\n    ios_base::sync_with_stdio(false);\n    cin.tie(NULL);\n    // TODO: Yechimni yozing\n    return 0;\n}\n",
            "java": "import java.util.Scanner;\n\npublic class Main {\n    public static void main(String[] args) {\n        Scanner scanner = new Scanner(System.in);\n        // TODO: Yechimni yozing\n    }\n}\n",
            "javascript": "const fs = require('fs');\n\nfunction solve() {\n    const input = fs.readFileSync(0, 'utf-8').trim();\n    // TODO: Yechimni yozing\n}\n\nsolve();\n",
        }

    sig = signature or {}
    fn_name = sig.get("name", "solve") or "solve"
    params = sig.get("params", []) or []
    ret_type = sig.get("return_type", "None") or "None"

    py_params = ", ".join(f"{p.get('name', 'arg')}: {p.get('type', 'str')}" for p in params)
    py_code = f"class Solution:\n    def {fn_name}(self, {py_params}) -> {ret_type}:\n        pass\n"

    cpp_ret = TYPE_MAP_CPP.get(ret_type, "void")
    cpp_params = []
    for p in params:
        t = p.get("type", "str")
        cpp_t = TYPE_MAP_CPP.get(t, "auto")
        if "vector" in cpp_t or cpp_t == "string":
            cpp_params.append(f"{cpp_t}& {p.get('name', 'arg')}")
        else:
            cpp_params.append(f"{cpp_t} {p.get('name', 'arg')}")
    cpp_params_str = ", ".join(cpp_params)
    cpp_code = f"#include <vector>\n#include <string>\nusing namespace std;\n\nclass Solution {{\npublic:\n    {cpp_ret} {fn_name}({cpp_params_str}) {{\n        \n    }}\n}};\n"

    java_ret = TYPE_MAP_JAVA.get(ret_type, "void")
    java_params = ", ".join(f"{TYPE_MAP_JAVA.get(p.get('type', 'str'), 'Object')} {p.get('name', 'arg')}" for p in params)
    java_code = f"class Solution {{\n    public {java_ret} {fn_name}({java_params}) {{\n        \n    }}\n}}\n"

    js_doc_params = "\n".join(f" * @param {{{p.get('type', 'any')}}} {p.get('name', 'arg')}" for p in params)
    js_param_names = ", ".join(p.get("name", "arg") for p in params)
    js_code = f"/**\n{js_doc_params}\n * @return {{{ret_type}}}\n */\nvar {fn_name} = function({js_param_names}) {{\n    \n}};\n"

    return {
        "python3": py_code,
        "cpp": cpp_code,
        "java": java_code,
        "javascript": js_code,
    }


def import_testcases_from_zip(
    version: ProblemVersion,
    zip_file,
    is_sample: bool = False,
    group_name: str = None,
) -> list[TestCase]:
    if not zipfile.is_zipfile(zip_file):
        raise ValueError("Yuborilgan fayl to'g'ri ZIP formatida emas.")

    created_cases = []
    group = None
    if group_name:
        group, _ = TestGroup.objects.get_or_create(version=version, name=group_name)

    with zipfile.ZipFile(zip_file, "r") as zf:
        file_list = zf.namelist()
        if len(file_list) > 500:
            raise ValueError("Xavfsizlik cheklovi: ZIP ichida juda ko'p fayllar mavjud (maksimal 500 ta).")
        total_size = sum(zf.getinfo(name).file_size for name in file_list)
        if total_size > 25 * 1024 * 1024:
            raise ValueError("Xavfsizlik cheklovi: ZIP faylning umumiy hajmi 25 MB dan oshmasligi kerak.")
        for name in file_list:
            if zf.getinfo(name).file_size > 5 * 1024 * 1024:
                raise ValueError(f"Xavfsizlik cheklovi: '{name}' fayli hajmi 5 MB dan oshmasligi kerak.")
            if ".." in name or name.startswith("/") or name.startswith("\\"):
                raise ValueError(f"Xavfsizlik cheklovi: ZIP ichida xavfli fayl yo'li aniqlandi ('{name}').")

        if "tests.json" in file_list:
            data = json.loads(zf.read("tests.json").decode("utf-8"))
            if not isinstance(data, list):
                raise ValueError("'tests.json' fayli testlar ro'yxati (array) bo'lishi kerak.")
            curr_order = version.test_cases.count() + 1
            with transaction.atomic():
                for item in data:
                    tc = TestCase.objects.create(
                        version=version,
                        group=group,
                        input_data=item.get("input", ""),
                        expected_output=item.get("output", ""),
                        is_sample=item.get("is_sample", is_sample),
                        explanation=item.get("explanation", ""),
                        order=curr_order,
                    )
                    curr_order += 1
                    created_cases.append(tc)
            return created_cases

        in_files = {}
        out_files = {}
        for name in file_list:
            if name.endswith("/") or name.endswith("\\") or name.startswith("__MACOSX"):
                continue
            base = os.path.basename(name)
            lower = base.lower()
            if any(lower.endswith(ext) for ext in [".in", ".input", ".in.txt"]):
                key = base.split(".")[0].replace("input", "").replace("in_", "").replace("in", "").strip("_- ")
                in_files[key or base] = name
            elif any(lower.endswith(ext) for ext in [".out", ".output", ".ans", ".out.txt"]):
                key = base.split(".")[0].replace("output", "").replace("out_", "").replace("out", "").replace("ans", "").strip("_- ")
                out_files[key or base] = name

        keys = sorted(in_files.keys())
        curr_order = version.test_cases.count() + 1
        with transaction.atomic():
            for key in keys:
                in_name = in_files[key]
                out_name = out_files.get(key)

                in_content = zf.read(in_name).decode("utf-8", errors="replace")
                out_content = zf.read(out_name).decode("utf-8", errors="replace") if out_name else ""

                tc = TestCase.objects.create(
                    version=version,
                    group=group,
                    input_data=in_content,
                    expected_output=out_content,
                    is_sample=is_sample,
                    order=curr_order,
                )
                curr_order += 1
                created_cases.append(tc)

    return created_cases


def publish_problem_version(version: ProblemVersion, user: User = None) -> ProblemVersion:
    latest_run = version.validation_runs.first()
    if not latest_run or latest_run.status != ValidationRun.Status.PASSED:
        raise ValueError("Masalani nashr qilishdan oldin validatsiyadan to'liq o'tkazish shart.")

    if version.test_cases.count() == 0:
        raise ValueError("Masalada kamida 1 ta test keys bo'lishi shart.")

    with transaction.atomic():
        version.problem.versions.filter(is_published=True).update(is_published=False)
        version.is_published = True
        version.status = ProblemVersion.Status.PUBLISHED
        version.save()

        problem = version.problem
        if version.statement_uz:
            problem.statement_uz = version.statement_uz
        if version.statement_en:
            problem.statement_en = version.statement_en

        if version.starter_templates.get("python3"):
            problem.starter_code = version.starter_templates["python3"]

        # Test cases stay on the version: grading reads TestCase rows directly.
        problem.visibility = VisibilityStatus.PUBLIC
        problem.save()

    return version


def apply_submission_result(submission: Submission) -> None:
    """Side effects of a judged submission: counters, contest score, activity, learning progress."""
    is_accepted = submission.status == Submission.Status.ACCEPTED
    problem = submission.problem
    user = submission.user
    first_accept = is_accepted and not Submission.objects.filter(
        user=user, problem=problem, status=Submission.Status.ACCEPTED
    ).exclude(id=submission.id).exists()

    Problem.objects.filter(id=problem.id).update(
        submission_count=F("submission_count") + 1,
        solved_count=F("solved_count") + (1 if first_accept else 0),
    )

    contest = submission.contest
    if is_accepted and contest:
        with transaction.atomic():
            part, _ = ContestParticipation.objects.select_for_update().get_or_create(
                contest=contest,
                user=user,
                defaults={"rating_before": user.rating, "rating_after": user.rating},
            )
            if not part.solved_problems.filter(id=problem.id).exists():
                part.solved_problems.add(problem)
                part.score += 100
                minutes_elapsed = max(0, int((submission.created_at - contest.start_time).total_seconds() / 60))
                part.penalty_minutes += minutes_elapsed
                part.save()

    record_user_activity(user)
    if is_accepted:
        from learning.services import record_internal_solve

        record_internal_solve(user, problem)


def calculate_elo_delta(rating_a: int, rating_b: int, actual_score: float, k: int = 32) -> int:
    expected_a = 1.0 / (1.0 + 10 ** ((rating_b - rating_a) / 400.0))
    return round(k * (actual_score - expected_a))


def update_contest_ratings(contest: Contest) -> list:
    if not contest.is_rated or contest.ratings_calculated or contest.visibility != VisibilityStatus.PUBLIC:
        return []

    participations = list(
        ContestParticipation.objects.filter(contest=contest)
        .select_related("user")
        .order_by("-score", "penalty_minutes", "id")
    )
    n = len(participations)
    if n == 0:
        return []

    for idx, p in enumerate(participations):
        p.rank = idx + 1
        p.rating_before = p.user.rating

    if n == 1:
        p = participations[0]
        p.rating_after = p.rating_before
        p.save()
        contest.ratings_calculated = True
        contest.save()
        return participations

    deltas = [0] * n
    for i in range(n):
        total_delta = 0
        for j in range(n):
            if i == j:
                continue
            if participations[i].rank < participations[j].rank:
                score_ij = 1.0
            elif participations[i].rank > participations[j].rank:
                score_ij = 0.0
            else:
                score_ij = 0.5
            total_delta += calculate_elo_delta(
                participations[i].rating_before,
                participations[j].rating_before,
                score_ij,
                k=max(16, 48 // max(1, n - 1)),
            )
        deltas[i] = total_delta

    for i, p in enumerate(participations):
        p.rating_after = max(800, p.rating_before + deltas[i])
        p.save()
        user = p.user
        user.rating = p.rating_after
        user.max_rating = max(user.max_rating, user.rating)
        user.save()

    contest.ratings_calculated = True
    contest.save()
    return participations

