from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from . import services
from .models import Lesson, PointsLedger, Track


def _lesson_problem_items(user, lesson):
    solved_int = services.solved_problem_ids(user)
    solved_ext = services.solved_external_ids(user)
    linked = set()
    if user.is_authenticated:
        linked = set(user.linked_accounts.filter(status="verified").values_list("platform", flat=True))
    items = []
    for lp in lesson.lesson_problems.select_related("problem", "external_problem").order_by("order", "id"):
        if lp.problem_id:
            p = lp.problem
            items.append({
                "kind": "internal", "slug": p.slug, "title": p.title_uz, "difficulty": p.difficulty,
                "is_required": lp.is_required, "points": services.points_for_difficulty(p.difficulty),
                "solved": p.id in solved_int, "order": lp.order,
            })
        else:
            e = lp.external_problem
            items.append({
                "kind": "external", "id": e.id, "platform": e.platform, "external_id": e.external_id, "title": e.title,
                "url": e.url, "rating": e.rating, "difficulty": e.difficulty, "hint": e.hint_uz,
                "is_required": lp.is_required, "points": services.points_for_external(e.rating, e.difficulty),
                "solved": e.id in solved_ext, "order": lp.order, "tags": e.tags,
                "account_linked": e.platform in linked,
            })
    return items


class TrackListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        out = []
        for track in Track.objects.filter(is_published=True):
            lessons = services.ordered_lessons(track)
            states = services.lesson_states(request.user, track, lessons)
            out.append({
                "slug": track.slug, "title": track.title, "description": track.description, "icon": track.icon,
                "is_unlocked": services.is_track_unlocked(request.user, track),
                "requires_track": track.requires_track.slug if track.requires_track else None,
                "lesson_count": len(lessons),
                "completed_count": sum(1 for s in states.values() if s == services.COMPLETED),
            })
        return Response(out)


class TrackDetailView(APIView):
    """The course map: modules and lessons with their lock state."""

    permission_classes = [AllowAny]

    def get(self, request, slug):
        track = get_object_or_404(Track, slug=slug, is_published=True)
        lessons = services.ordered_lessons(track)
        states = services.lesson_states(request.user, track, lessons)
        modules = {}
        for lesson in lessons:
            m = lesson.module
            entry = modules.setdefault(m.id, {"slug": m.slug, "title": m.title, "order": m.order, "lessons": []})
            done, total = services.required_progress(request.user, lesson)
            entry["lessons"].append({
                "slug": lesson.slug, "title": lesson.title, "order": lesson.order, "state": states[lesson.id],
                "required_solved": done, "required_total": total,
            })
        return Response({
            "slug": track.slug, "title": track.title, "description": track.description,
            "is_unlocked": services.is_track_unlocked(request.user, track),
            "requires_track": track.requires_track.slug if track.requires_track else None,
            "modules": sorted(modules.values(), key=lambda m: m["order"]),
        })


class LessonDetailView(APIView):
    permission_classes = [AllowAny]

    def get(self, request, slug):
        lesson = get_object_or_404(Lesson.objects.select_related("module__track"), slug=slug, is_published=True)
        track = lesson.module.track
        lessons = services.ordered_lessons(track)
        states = services.lesson_states(request.user, track, lessons)
        state = states.get(lesson.id, services.LOCKED)
        if state == services.LOCKED:
            reason = services.lock_reason(request.user, lesson)
            return Response({
                "detail": reason.message, "locked": True, "slug": lesson.slug, "title": lesson.title,
                "previous_lesson": reason.previous_lesson_slug, "required_track": reason.required_track_slug,
            }, status=status.HTTP_403_FORBIDDEN)
        idx = [l.id for l in lessons].index(lesson.id)
        prev_l = lessons[idx - 1] if idx > 0 else None
        next_l = lessons[idx + 1] if idx + 1 < len(lessons) else None
        read = False
        if request.user.is_authenticated:
            read = lesson.user_states.filter(user=request.user, read_at__isnull=False).exists()
        done, total = services.required_progress(request.user, lesson)
        return Response({
            "slug": lesson.slug, "title": lesson.title, "track": track.slug, "track_title": track.title,
            "module": lesson.module.title, "module_order": lesson.module.order, "order": lesson.order,
            "body_html": lesson.body_html, "state": state, "is_read": read,
            "required_solved": done, "required_total": total,
            "problems": _lesson_problem_items(request.user, lesson),
            "previous_lesson": {"slug": prev_l.slug, "title": prev_l.title} if prev_l else None,
            "next_lesson": {"slug": next_l.slug, "title": next_l.title, "state": states[next_l.id]} if next_l else None,
        })


class LessonReadView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, slug):
        lesson = get_object_or_404(Lesson.objects.select_related("module__track"), slug=slug, is_published=True)
        if services.lesson_state(request.user, lesson) == services.LOCKED:
            return Response({"detail": services.lock_reason(request.user, lesson).message}, status=status.HTTP_403_FORBIDDEN)
        state = services.mark_read(request.user, lesson)
        done, total = services.required_progress(request.user, lesson)
        return Response({
            "is_read": True, "completed": state.completed_at is not None,
            "required_solved": done, "required_total": total,
        })


class MyPointsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        entries = PointsLedger.objects.filter(user=request.user)[:100]
        return Response({
            "total": request.user.xp,
            "entries": [{"delta": e.delta, "reason": e.reason, "created_at": e.created_at} for e in entries],
        })
