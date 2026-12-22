"""Course placement of problems for the open problem list.

For a page of problems this answers, in a fixed number of queries: which lesson each problem
belongs to, whether it is a required or bonus problem there, whether the lesson is open for the
user, and where it sits in the course order (so the list can follow the learning path).
"""
from core.models import Submission

from .models import LessonProblem, Track
from .services import LOCKED, lesson_states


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
