"""Course placement of problems for the open problem list.

For a page of problems this answers, in a fixed number of queries: which lesson each problem
belongs to, whether it is a required or bonus problem there, whether the lesson is open for the
user, and where it sits in the course order (so the list can follow the learning path).
"""
from core.models import Problem, Submission, VisibilityStatus

from .models import LessonProblem, Track
from .services import COMPLETED, LOCKED, lesson_states, ordered_lessons, required_progress


def course_placement(user, problem_ids) -> dict:
    """problem id -> placement dict (first lesson in course order wins)."""
    links = (
        LessonProblem.objects.filter(problem_id__in=problem_ids, lesson__is_published=True)
        .select_related("lesson__module__track")
        .defer("lesson__body_md", "lesson__body_html")
        .order_by("lesson__module__track__order", "lesson__module__order", "lesson__order", "order", "id")
    )
    placement, states_by_track = {}, {}
    for link in links:
        if link.problem_id in placement:
            continue
        lesson = link.lesson
        track = lesson.module.track
        if track.id not in states_by_track:
            states_by_track[track.id] = lesson_states(user, track)
        placement[link.problem_id] = {
            "sort_key": (0, track.order, lesson.module.order, lesson.order, link.order, link.id),
            "course": {
                "track_slug": track.slug,
                "track_title": track.title,
                "module_title": lesson.module.title,
                "lesson_slug": lesson.slug,
                "lesson_title": lesson.title,
                "is_required": link.is_required,
                "locked": states_by_track[track.id].get(lesson.id, LOCKED) == LOCKED,
            },
        }
    return placement


def submission_statuses(user, problem_ids) -> dict:
    """problem id -> "solved" | "attempted" for the user (missing means unsolved)."""
    if not (user and user.is_authenticated):
        return {}
    rows = Submission.objects.filter(user=user, problem_id__in=problem_ids).values_list("problem_id", "status")
    out = {}
    for problem_id, status in rows:
        if status == Submission.Status.ACCEPTED:
            out[problem_id] = "solved"
        else:
            out.setdefault(problem_id, "attempted")
    return out


def track_titles() -> list[dict]:
    return [{"slug": t.slug, "title": t.title} for t in Track.objects.filter(is_published=True).order_by("order", "id")]


def problem_neighbors(user, problem, lesson_slug=None) -> dict:
    """Where "previous" and "next" lead from a problem page.

    A lesson problem follows its lesson's order (required, then bonus, as the lesson page shows
    them). A standalone problem follows the other standalone problems.
    """
    links = (
        LessonProblem.objects.filter(problem=problem, lesson__is_published=True)
        .select_related("lesson__module__track")
        .order_by("lesson__module__track__order", "lesson__module__order", "lesson__order", "id")
    )
    link = (links.filter(lesson__slug=lesson_slug).first() if lesson_slug else None) or links.first()
    lesson_info = None
    if link:
        lesson = link.lesson
        track = lesson.module.track
        siblings = [
            lp.problem
            for lp in lesson.lesson_problems.filter(problem__visibility=VisibilityStatus.PUBLIC)
            .select_related("problem")
            .order_by("-is_required", "order", "id")
        ]
        lessons = ordered_lessons(track)
        states = lesson_states(user, track, lessons)
        position = [l.id for l in lessons].index(lesson.id)
        following = lessons[position + 1] if position + 1 < len(lessons) else None
        done, total = required_progress(user, lesson)
        lesson_info = {
            "slug": lesson.slug,
            "title": lesson.title,
            "track_slug": track.slug,
            "is_read": bool(user.is_authenticated)
            and lesson.user_states.filter(user=user, read_at__isnull=False).exists(),
            "completed": states[lesson.id] == COMPLETED,
            "required_solved": done,
            "required_total": total,
            "next_lesson": {"slug": following.slug, "title": following.title, "state": states[following.id]}
            if following else None,
        }
    else:
        siblings = list(
            Problem.objects.filter(visibility=VisibilityStatus.PUBLIC, lesson_links__isnull=True)
            .only("id", "slug", "title_uz", "created_at")
            .order_by("created_at", "id")
        )

    ids = [p.id for p in siblings]
    at = ids.index(problem.id) if problem.id in ids else None

    def brief(i):
        if at is None or not 0 <= i < len(siblings):
            return None
        return {"slug": siblings[i].slug, "title": siblings[i].title_uz}

    return {
        "lesson": lesson_info,
        "index": None if at is None else at + 1,
        "total": len(siblings),
        "previous": None if at is None else brief(at - 1),
        "next": None if at is None else brief(at + 1),
    }
