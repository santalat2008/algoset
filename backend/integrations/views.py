from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from core.models import User

from . import services
from .clients import NotSupported, PlatformError, PlatformUnavailable
from django.utils import timezone

from .models import CatalogProblem, ExternalContest, ExternalProblem, LinkedAccount, Platform

UNAVAILABLE = "Platforma hozir javob bermayapti. Birozdan so'ng qayta urinib ko'ring."


class PlatformCallThrottle(UserRateThrottle):
    scope = "platform"
    rate = "20/minute"


def account_data(acc: LinkedAccount) -> dict:
    return {
        "platform": acc.platform, "platform_name": acc.get_platform_display(), "handle": acc.handle,
        "status": acc.status, "verified_at": acc.verified_at, "rating": acc.rating, "max_rating": acc.max_rating,
        "rated_contests": acc.rated_contests, "solved_count": acc.solved_count, "last_synced_at": acc.last_synced_at,
        "instructions": None if acc.is_verified else services.instructions(acc),
        "verification_token": acc.verification_token or None,
    }


def platform_error_response(exc):
    if isinstance(exc, services.LinkError):
        return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
    if isinstance(exc, NotSupported):
        return Response({"detail": str(exc)}, status=status.HTTP_501_NOT_IMPLEMENTED)
    if isinstance(exc, PlatformError):
        return Response({"detail": str(exc)}, status=status.HTTP_400_BAD_REQUEST)
    return Response({"detail": UNAVAILABLE}, status=status.HTTP_503_SERVICE_UNAVAILABLE)


PLATFORM_ERRORS = (services.LinkError, NotSupported, PlatformError, PlatformUnavailable)


class PlatformListView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response([
            {"platform": "codeforces", "name": "Codeforces", "supported": True, "verification": "compile_error_1A"},
            {"platform": "leetcode", "name": "LeetCode", "supported": True, "experimental": True, "verification": "profile_token"},
            {"platform": "robocontest", "name": "Robocontest", "supported": True, "experimental": True,
             "verification": "compile_error_A0001", "rating": False},
        ])


class AccountListView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [PlatformCallThrottle]

    def get(self, request):
        return Response([account_data(a) for a in request.user.linked_accounts.all()])

    def post(self, request):
        try:
            acc = services.start_link(request.user, request.data.get("platform", ""), request.data.get("handle", ""))
        except PLATFORM_ERRORS as exc:
            return platform_error_response(exc)
        return Response(account_data(acc), status=status.HTTP_201_CREATED)


class AccountDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, platform):
        deleted, _ = LinkedAccount.objects.filter(user=request.user, platform=platform).delete()
        return Response(status=status.HTTP_204_NO_CONTENT if deleted else status.HTTP_404_NOT_FOUND)


class AccountVerifyView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [PlatformCallThrottle]

    def post(self, request, platform):
        acc = get_object_or_404(LinkedAccount, user=request.user, platform=platform)
        try:
            ok = services.verify_link(acc)
            if ok:
                services.sync_account(acc, full_history=True)
        except PLATFORM_ERRORS as exc:
            return platform_error_response(exc)
        acc.refresh_from_db()
        if not ok:
            return Response({**account_data(acc), "detail": "Tasdiqlash hali topilmadi. Ko'rsatmani bajarib, qayta urinib ko'ring."},
                            status=status.HTTP_409_CONFLICT)
        return Response(account_data(acc))


class AccountSyncView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [PlatformCallThrottle]

    def post(self, request, platform):
        acc = get_object_or_404(LinkedAccount, user=request.user, platform=platform, status=LinkedAccount.Status.VERIFIED)
        try:
            new = services.sync_account(acc)
        except PLATFORM_ERRORS as exc:
            return platform_error_response(exc)
        acc.refresh_from_db()
        return Response({**account_data(acc), "new_solves": len(new)})


class ExternalProblemCheckView(APIView):
    """POST after solving a curated problem on its platform: verify via API and award points once."""

    permission_classes = [IsAuthenticated]
    throttle_classes = [PlatformCallThrottle]

    def post(self, request, pk):
        ext = get_object_or_404(ExternalProblem, pk=pk)
        if not services.can_access_external(request.user, ext):
            return Response({"detail": "Bu masala yopiq darsga tegishli.", "locked": True}, status=status.HTTP_403_FORBIDDEN)
        try:
            result = services.check_solve(request.user, ext)
        except PLATFORM_ERRORS as exc:
            return platform_error_response(exc)
        return Response(result)


class MyRatingView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        data = services.combined_rating(request.user.linked_accounts.all())
        data["points"] = request.user.xp
        data["accounts"] = [account_data(a) for a in request.user.linked_accounts.all()]
        return Response(data)


class LeaderboardView(APIView):
    """Everyone with points or a verified rating: ranked by Algo Set points, then combined rating."""

    permission_classes = [AllowAny]

    def get(self, request):
        verified = Q(linked_accounts__status=LinkedAccount.Status.VERIFIED)
        users = (
            User.objects.filter(Q(xp__gt=0) | verified, is_active=True)
            .prefetch_related("linked_accounts").distinct()
        )
        rows = []
        for u in users:
            r = services.combined_rating(u.linked_accounts.all())
            if r["combined"] is None and not u.xp:
                continue
            rows.append({"username": u.username, "combined": r["combined"], "points": u.xp, "parts": r["parts"]})
        rows.sort(key=lambda x: (-x["points"], -(x["combined"] or 0), x["username"]))
        for i, row in enumerate(rows, start=1):
            row["rank"] = i
        return Response(rows[:100])


class CatalogPagination(PageNumberPagination):
    page_size = 30


class CatalogView(APIView):
    """Browse Codeforces / Robocontest problems. Filters: platform, level, q, tag; random=1 picks one."""

    permission_classes = [AllowAny]

    def get(self, request):
        params = request.query_params
        platform = params.get("platform") or Platform.CODEFORCES
        qs = CatalogProblem.objects.filter(platform=platform)
        if params.get("level"):
            qs = qs.filter(level=params["level"])
        for name, lookup in (("min_rating", "rating__gte"), ("max_rating", "rating__lte")):
            value = params.get(name, "")
            if value.isascii() and value.isdigit():
                qs = qs.filter(**{lookup: int(value[:5])})
        query = (params.get("q") or "").strip()[:100]
        if query:
            qs = qs.filter(Q(title__icontains=query) | Q(external_id__iexact=query) | Q(tags__icontains=query))

        solved = set()
        if request.user.is_authenticated:
            account = request.user.linked_accounts.filter(platform=platform, status=LinkedAccount.Status.VERIFIED).first()
            solved = set(account.solved_ids or []) if account else set()

        def row(p):
            return {"platform": p.platform, "external_id": p.external_id, "title": p.title, "url": p.url,
                    "level": p.level, "rating": p.rating, "tags": p.tags, "solved_count": p.solved_count,
                    "solved": p.external_id in solved}

        if params.get("random"):
            pick = qs.exclude(external_id__in=solved).order_by("?").first()
            return Response(row(pick) if pick else None)
        paginator = CatalogPagination()
        page = paginator.paginate_queryset(qs, request, view=self)
        return paginator.get_paginated_response([row(p) for p in page])


class UpcomingContestsView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        qs = ExternalContest.objects.filter(start_time__gte=timezone.now() - timezone.timedelta(hours=6))
        platform = request.query_params.get("platform")
        if platform:
            qs = qs.filter(platform=platform)
        return Response([
            {"id": c.id, "platform": c.platform, "platform_name": c.get_platform_display(), "name": c.name,
             "start_time": c.start_time, "duration_seconds": c.duration_seconds, "url": c.url}
            for c in qs[:100]
        ])
