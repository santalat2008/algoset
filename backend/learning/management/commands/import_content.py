"""Sync the git-authored curriculum (content/uz) into the database.

    python manage.py import_content            # import / update everything
    python manage.py import_content --dry-run  # parse and report only

Idempotent: re-running changes only what differs. Lessons removed from the
manifest are unpublished (user progress is kept). Problem test data changes
create a new published ProblemVersion, so old submissions stay traceable.
"""

from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from core.models import Problem, ProblemVersion, TestCase, User, VisibilityStatus
from integrations.models import ExternalProblem, Platform
from learning.content import TRACK_META, load_manifest, load_problem_files, render_markdown
from learning.models import Lesson, LessonProblem, Module, Track

CONTENT_AUTHOR = "algoset-content"
DIFFICULTIES = {"Easy", "Medium", "Hard"}
CHECKERS = {c.value for c in ProblemVersion.CheckerType}
EXTERNAL_URLS = {
    Platform.CODEFORCES: lambda pid: "https://codeforces.com/problemset/problem/{}/{}".format(*_split_cf(pid)),
    Platform.LEETCODE: lambda pid: f"https://leetcode.com/problems/{pid}/",
    Platform.ROBOCONTEST: lambda pid: f"https://robocontest.uz/tasks/{pid}",
}


def _split_cf(pid: str) -> tuple[str, str]:
    i = 0
    while i < len(pid) and pid[i].isdigit():
        i += 1
    return pid[:i], pid[i:]


def default_content_root() -> Path:
    return Path(getattr(settings, "CONTENT_ROOT", Path(settings.BASE_DIR).parent / "content" / "uz"))


class Command(BaseCommand):
    help = "Import Markdown lessons and TOML problems from content/uz into the learning tracks."

    def add_arguments(self, parser):
        parser.add_argument("--root", default=None, help="Content root (default: <repo>/content/uz)")
        parser.add_argument("--dry-run", action="store_true")

    def handle(self, *args, **opts):
        root = Path(opts["root"]) if opts["root"] else default_content_root()
        if not (root / "README.md").exists():
            raise CommandError(f"Content manifest not found: {root / 'README.md'}")
        modules = load_manifest(root)
        problems = load_problem_files(root) if (root / "problems").exists() else []
        lesson_slugs = {l.slug for m in modules for l in m.lessons}
        self._validate(problems, lesson_slugs)
        self.stdout.write(f"Manifest: {len(modules)} modules, {len(lesson_slugs)} lessons, {len(problems)} problem entries")
        if opts["dry_run"]:
            self.stdout.write(self.style.WARNING("Dry run: nothing written."))
            return
        with transaction.atomic():
            stats = self._import(modules, problems)
        self.stdout.write(self.style.SUCCESS(
            "Imported: {tracks} tracks, {modules} modules, {lessons} lessons ({lessons_changed} changed), "
            "{problems} problems ({versions} new test versions), {externals} external problems, {links} lesson links".format(**stats)
        ))

    # ------------------------------------------------------------------
    def _validate(self, problems, lesson_slugs):
        errors = []
        seen = set()
        for p in problems:
            where = f"{p['_file']}: {p.get('slug') or p.get('id')}"
            # A problem may stand alone (no lesson): open to everyone. External ones must belong to a lesson.
            if p.get("lesson") not in lesson_slugs and (p.get("lesson") or p["_kind"] != "problem"):
                errors.append(f"{where}: unknown lesson '{p.get('lesson')}'")
            if p["_kind"] == "problem":
                if not p.get("slug") or not p.get("title") or not p.get("statement"):
                    errors.append(f"{where}: slug, title and statement are required")
                if p.get("slug") in seen:
                    errors.append(f"{where}: duplicate slug")
                seen.add(p.get("slug"))
                if p.get("difficulty", "Easy") not in DIFFICULTIES:
                    errors.append(f"{where}: difficulty must be one of {sorted(DIFFICULTIES)}")
                if p.get("checker", "normalized") not in CHECKERS:
                    errors.append(f"{where}: unknown checker")
                tests = p.get("tests") or []
                takes_input = any(str(t.get("input", "")).strip() for t in tests)
                if not tests:
                    errors.append(f"{where}: needs tests")
                elif takes_input and not any(t.get("sample") for t in tests):
                    errors.append(f"{where}: problems with input need at least one sample test")
            else:
                if p.get("platform") not in Platform.values or not p.get("id") or not p.get("title"):
                    errors.append(f"{where}: external needs platform, id, title")
        if errors:
            raise CommandError("Content errors:\n  " + "\n  ".join(errors))

    def _content_author(self) -> User:
        user, created = User.objects.get_or_create(
            username=CONTENT_AUTHOR,
            defaults={"email": "content@algoset.invalid", "role": User.Role.AUTHOR, "is_active": False, "is_email_verified": True},
        )
        if created:
            user.set_unusable_password()
            user.save()
        return user

    def _import(self, modules, problems):
        stats = dict(tracks=0, modules=0, lessons=0, lessons_changed=0, problems=0, versions=0, externals=0, links=0)
        tracks = {}
        for slug, meta in TRACK_META.items():
            track, _ = Track.objects.update_or_create(
                slug=slug, defaults={"title": meta["title"], "icon": meta["icon"], "order": meta["order"], "description": meta["description"]}
            )
            tracks[slug] = track
        if tracks["algorithms"].requires_track_id is None:
            tracks["algorithms"].requires_track = tracks["python"]
            tracks["algorithms"].save(update_fields=["requires_track"])
        stats["tracks"] = len(tracks)

        lessons_by_slug = {}
        seen_lessons = set()
        for spec in modules:
            module, _ = Module.objects.update_or_create(
                slug=spec.slug, defaults={"track": tracks[spec.track], "title": spec.title, "order": spec.order}
            )
            stats["modules"] += 1
            for ls in spec.lessons:
                lesson = Lesson.objects.filter(slug=ls.slug).first()
                rel = str(ls.path.relative_to(ls.path.parents[2])).replace("\\", "/")
                if lesson is None or lesson.body_md != ls.body_md or lesson.title != ls.title or lesson.module_id != module.id or lesson.order != ls.order or not lesson.is_published:
                    lesson, _ = Lesson.objects.update_or_create(
                        slug=ls.slug,
                        defaults={"module": module, "title": ls.title, "order": ls.order, "body_md": ls.body_md,
                                  "body_html": render_markdown(ls.body_md), "source_path": rel, "is_published": True},
                    )
                    stats["lessons_changed"] += 1
                lessons_by_slug[ls.slug] = lesson
                seen_lessons.add(lesson.id)
                stats["lessons"] += 1
        Lesson.objects.exclude(id__in=seen_lessons).update(is_published=False)

        author = self._content_author()
        desired_links: dict[int, list[tuple[str, object, bool]]] = {}
        for entry in problems:
            lesson = lessons_by_slug.get(entry.get("lesson"))
            if lesson is None:
                _, new_version = self._upsert_problem(entry, author)
                stats["problems"] += 1
                stats["versions"] += int(new_version)
                continue
            if entry["_kind"] == "problem":
                problem, new_version = self._upsert_problem(entry, author)
                stats["problems"] += 1
                stats["versions"] += int(new_version)
                desired_links.setdefault(lesson.id, []).append(("problem", problem, bool(entry.get("required", True))))
            else:
                ext = self._upsert_external(entry)
                stats["externals"] += 1
                desired_links.setdefault(lesson.id, []).append(("external", ext, bool(entry.get("required", False))))

        for lesson in lessons_by_slug.values():
            wanted = desired_links.get(lesson.id, [])
            keep = []
            for order, (kind, target, required) in enumerate(wanted, start=1):
                lookup = {"lesson": lesson, "problem": target} if kind == "problem" else {"lesson": lesson, "external_problem": target}
                link, _ = LessonProblem.objects.update_or_create(**lookup, defaults={"order": order, "is_required": required})
                keep.append(link.id)
                stats["links"] += 1
            lesson.lesson_problems.exclude(id__in=keep).delete()
        return stats

    def _statement_html(self, entry) -> str:
        parts = [entry["statement"].strip()]
        if entry.get("input_format"):
            parts.append("### Kiritish\n\n" + entry["input_format"].strip())
        if entry.get("output_format"):
            parts.append("### Chiqarish\n\n" + entry["output_format"].strip())
        return render_markdown("\n\n".join(parts))

    def _upsert_problem(self, entry, author) -> tuple[Problem, bool]:
        statement = self._statement_html(entry)
        starter = entry.get("starter") or "# Yechimingizni shu yerga yozing\n"
        existing = Problem.objects.filter(slug=entry["slug"]).exclude(author=author).first()
        if existing is not None:
            raise CommandError(
                f"Slug '{entry['slug']}' already belongs to a problem by '{existing.author.username}'. "
                "Rename the content problem; user problems are never overwritten."
            )
        problem, _ = Problem.objects.update_or_create(
            slug=entry["slug"],
            defaults={
                "title_uz": entry["title"], "title_en": entry["title"],
                "statement_uz": statement, "statement_en": statement,
                "difficulty": entry.get("difficulty", "Easy"), "starter_code": starter,
                "visibility": VisibilityStatus.PUBLIC, "author": author,
            },
        )
        tests = [(str(t.get("input", "")), str(t.get("output", "")).strip(), bool(t.get("sample", False)), str(t.get("explanation", ""))) for t in entry["tests"]]
        tl = int(entry.get("time_limit_ms", 1000))
        ml = int(entry.get("memory_limit_mb", 256))
        checker = entry.get("checker", ProblemVersion.CheckerType.NORMALIZED)
        current = problem.versions.filter(is_published=True).first()
        if current is not None:
            current_tests = [(tc.input_data, tc.expected_output, tc.is_sample, tc.explanation) for tc in current.test_cases.order_by("order", "id")]
            same = (current_tests == tests and current.time_limit_ms == tl and current.memory_limit_mb == ml
                    and current.checker_type == checker and current.execution_mode == ProblemVersion.ExecutionMode.STANDARD_IO)
            if same:
                updates = {"statement_uz": statement, "reference_solution": entry.get("solution", ""), "starter_templates": {"python3": starter}}
                ProblemVersion.objects.filter(id=current.id).update(**updates)
                return problem, False
        last = problem.versions.order_by("-version_number").first()
        problem.versions.filter(is_published=True).update(is_published=False)
        version = ProblemVersion.objects.create(
            problem=problem,
            version_number=(last.version_number + 1) if last else 1,
            status=ProblemVersion.Status.PUBLISHED,
            is_published=True,
            execution_mode=ProblemVersion.ExecutionMode.STANDARD_IO,
            function_signature={},
            starter_templates={"python3": starter},
            statement_uz=statement,
            statement_en=statement,
            time_limit_ms=tl,
            memory_limit_mb=ml,
            checker_type=checker,
            reference_solution=entry.get("solution", ""),
            created_by=author,
        )
        TestCase.objects.bulk_create([
            TestCase(version=version, input_data=i, expected_output=o, is_sample=s, explanation=e, order=n)
            for n, (i, o, s, e) in enumerate(tests, start=1)
        ])
        return problem, True

    def _upsert_external(self, entry) -> ExternalProblem:
        platform = entry["platform"]
        pid = str(entry["id"])
        url = entry.get("url") or EXTERNAL_URLS[platform](pid)
        ext, _ = ExternalProblem.objects.update_or_create(
            platform=platform, external_id=pid,
            defaults={"title": entry["title"], "url": url, "rating": entry.get("rating"), "difficulty": entry.get("difficulty", ""),
                      "tags": entry.get("tags", []), "hint_uz": entry.get("hint", "")},
        )
        return ext
