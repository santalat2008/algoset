"""Gating and points. Every rule about locking, completion and points lives here."""

from dataclasses import dataclass

from django.conf import settings
from django.db import IntegrityError, transaction
from django.db.models import F
from django.utils import timezone

from .models import Lesson, LessonProblem, PointsLedger, Solve, Track, UserLessonState

LOCKED = "locked"
UNLOCKED = "unlocked"
COMPLETED = "completed"

DEFAULT_POINTS = {"Easy": 10, "Medium": 25, "Hard": 50}


def points_for_difficulty(difficulty: str) -> int:
    table = getattr(settings, "POINTS_BY_DIFFICULTY", DEFAULT_POINTS)
    return int(table.get(difficulty, table.get("Easy", 10)))


def points_for_external(rating: int | None, difficulty: str = "") -> int:
    """External problems: Codeforces rating / 100 (800 -> 8, 1500 -> 15), else the difficulty table."""
    if rating:
        return max(5, int(rating) // 100)
    return points_for_difficulty(difficulty or "Easy")


def bypasses_gating(user) -> bool:
    return bool(user and user.is_authenticated and getattr(user, "role", "") in ("admin", "superadmin"))


# ---------------------------------------------------------------------------
# Ordering and state
# ---------------------------------------------------------------------------

def ordered_lessons(track: Track) -> list[Lesson]:
    return list(
        Lesson.objects.filter(module__track=track, is_published=True)
        .select_related("module")
        .order_by("module__order", "order", "id")
    )


def _completed_ids(user, lesson_ids) -> set[int]:
    if not (user and user.is_authenticated):
        return set()
    return set(
        UserLessonState.objects.filter(user=user, lesson_id__in=lesson_ids, completed_at__isnull=False)
        .values_list("lesson_id", flat=True)
    )


def is_track_unlocked(user, track: Track) -> bool:
    if bypasses_gating(user) or track.requires_track_id is None:
        return True
    required = ordered_lessons(track.requires_track)
    if not required:
        return True
    return len(_completed_ids(user, [l.id for l in required])) == len(required)


def lesson_states(user, track: Track, lessons: list[Lesson] | None = None) -> dict[int, str]:
    """Map lesson id -> locked / unlocked / completed for the whole track."""
    lessons = lessons if lessons is not None else ordered_lessons(track)
    completed = _completed_ids(user, [l.id for l in lessons])
    bypass = bypasses_gating(user)
    track_open = is_track_unlocked(user, track)
    states = {}
    previous_done = True
    for lesson in lessons:
        if lesson.id in completed:
            states[lesson.id] = COMPLETED
        elif bypass or (track_open and previous_done):
            states[lesson.id] = UNLOCKED
        else:
            states[lesson.id] = LOCKED
        previous_done = lesson.id in completed
    return states


def lesson_state(user, lesson: Lesson) -> str:
    return lesson_states(user, lesson.module.track).get(lesson.id, LOCKED)


def previous_lesson(lesson: Lesson) -> Lesson | None:
    lessons = ordered_lessons(lesson.module.track)
    for prev, cur in zip(lessons, lessons[1:]):
        if cur.id == lesson.id:
            return prev
    return None


@dataclass
class LockReason:
    message: str
    previous_lesson_slug: str | None = None
    required_track_slug: str | None = None


def lock_reason(user, lesson: Lesson) -> LockReason:
    track = lesson.module.track
    if not is_track_unlocked(user, track):
        return LockReason(
            f"Bu yo'nalish '{track.requires_track.title}' yo'nalishi to'liq tugatilgandan keyin ochiladi.",
            required_track_slug=track.requires_track.slug,
        )
    prev = previous_lesson(lesson)
    return LockReason(
        f"Bu dars hali yopiq. Avval '{prev.title}' darsini o'qing va uning majburiy masalalarini yeching." if prev
        else "Bu dars hali yopiq.",
        previous_lesson_slug=prev.slug if prev else None,
    )


# ---------------------------------------------------------------------------
# Problems inside lessons
# ---------------------------------------------------------------------------

def solved_problem_ids(user) -> set[int]:
    if not (user and user.is_authenticated):
        return set()
    return set(Solve.objects.filter(user=user, problem__isnull=False).values_list("problem_id", flat=True))


def solved_external_ids(user) -> set[int]:
    if not (user and user.is_authenticated):
        return set()
    return set(Solve.objects.filter(user=user, external_problem__isnull=False).values_list("external_problem_id", flat=True))


def required_progress(user, lesson: Lesson) -> tuple[int, int]:
    """(solved required, total required) for a lesson."""
    links = list(lesson.lesson_problems.filter(is_required=True))
    solved_int, solved_ext = solved_problem_ids(user), solved_external_ids(user)
    done = sum(1 for lp in links if (lp.problem_id in solved_int if lp.problem_id else lp.external_problem_id in solved_ext))
    return done, len(links)


def can_access_problem(user, problem) -> bool:
    """Problems that belong to lessons are reachable only through an unlocked lesson."""
    if bypasses_gating(user):
        return True
    if user and user.is_authenticated and problem.author_id == user.id:
        return True
    lessons = list(Lesson.objects.filter(lesson_problems__problem=problem, is_published=True).select_related("module__track").distinct())
    if not lessons:
        return True
    return any(lesson_state(user, lesson) != LOCKED for lesson in lessons)


# ---------------------------------------------------------------------------
# Progress mutations
# ---------------------------------------------------------------------------

def evaluate_completion(user, lesson: Lesson) -> bool:
    """Mark the lesson completed if it was read and all required problems are solved. Never un-completes."""
    state, _ = UserLessonState.objects.get_or_create(user=user, lesson=lesson)
    if state.completed_at:
        return True
    if not state.read_at:
        return False
    done, total = required_progress(user, lesson)
    if done < total:
        return False
    state.completed_at = timezone.now()
    state.save(update_fields=["completed_at"])
    return True


def mark_read(user, lesson: Lesson) -> UserLessonState:
    state, _ = UserLessonState.objects.get_or_create(user=user, lesson=lesson)
    if not state.read_at:
        state.read_at = timezone.now()
        state.save(update_fields=["read_at"])
    evaluate_completion(user, lesson)
    state.refresh_from_db()
    return state


def _award(user, solve: Solve, reason: str) -> None:
    if solve.points:
        PointsLedger.objects.create(user=user, delta=solve.points, reason=reason, solve=solve)
        type(user).objects.filter(id=user.id).update(xp=F("xp") + solve.points)
        user.refresh_from_db(fields=["xp"])


def _reevaluate_lessons(user, links) -> None:
    for lesson in {lp.lesson for lp in links}:
        if lesson_state(user, lesson) != LOCKED:
            evaluate_completion(user, lesson)


def record_internal_solve(user, problem) -> Solve | None:
    """Called after an Accepted verdict. Returns the new Solve, or None if it was already solved."""
    try:
        with transaction.atomic():
            solve = Solve.objects.create(user=user, problem=problem, points=points_for_difficulty(problem.difficulty))
            _award(user, solve, f"Masala yechildi: {problem.slug} ({problem.difficulty})")
    except IntegrityError:
        return None
    _reevaluate_lessons(user, LessonProblem.objects.filter(problem=problem).select_related("lesson__module__track"))
    return solve


def record_external_solve(user, external_problem) -> Solve | None:
    """Called when a platform API confirms an accepted solution."""
    try:
        with transaction.atomic():
            solve = Solve.objects.create(
                user=user,
                external_problem=external_problem,
                points=points_for_external(external_problem.rating, external_problem.difficulty),
            )
            _award(user, solve, f"Tashqi masala yechildi: {external_problem}")
    except IntegrityError:
        return None
    _reevaluate_lessons(user, LessonProblem.objects.filter(external_problem=external_problem).select_related("lesson__module__track"))
    return solve
