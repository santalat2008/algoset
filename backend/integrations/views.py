from django.db.models import Q
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import UserRateThrottle
from rest_framework.views import APIView

from core.models import User

from . import services
from .clients import NotSupported, PlatformError, PlatformUnavailable
from django.utils import timezone

from .models import ExternalContest, ExternalProblem, LinkedAccount, Platform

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
    """Users ranked by combined rating (only verified accounts with rated contests count)."""

    permission_classes = [AllowAny]

    def get(self, request):
        users = (
            User.objects.filter(linked_accounts__status=LinkedAccount.Status.VERIFIED, is_active=True)
            .prefetch_related("linked_accounts").distinct()
        )
        rows = []
        for u in users:
            r = services.combined_rating(u.linked_accounts.all())
            if r["combined"] is not None:
                rows.append({"username": u.username, "combined": r["combined"], "points": u.xp, "parts": r["parts"]})
        rows.sort(key=lambda x: (-x["combined"], x["username"]))
        for i, row in enumerate(rows, start=1):
            row["rank"] = i
        return Response(rows[:100])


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
