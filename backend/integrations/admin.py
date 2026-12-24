from django.contrib import admin

from .models import CatalogProblem, ExternalContest, ExternalProblem, LinkedAccount


@admin.register(ExternalProblem)
class ExternalProblemAdmin(admin.ModelAdmin):
    list_display = ("platform", "external_id", "title", "rating", "difficulty")
    list_filter = ("platform",)
    search_fields = ("external_id", "title")


@admin.register(LinkedAccount)
class LinkedAccountAdmin(admin.ModelAdmin):
    list_display = ("user", "platform", "handle", "status", "rating", "rated_contests", "last_synced_at")
    list_filter = ("platform", "status")
    search_fields = ("user__username", "handle")
    actions = ["mark_verified"]

    @admin.action(description="Mark as verified (manual check, e.g. Robocontest)")
    def mark_verified(self, request, queryset):
        from django.utils import timezone

        queryset.update(status=LinkedAccount.Status.VERIFIED, verified_at=timezone.now(), verification_token="")


@admin.register(ExternalContest)
class ExternalContestAdmin(admin.ModelAdmin):
    list_display = ("platform", "name", "start_time", "duration_seconds")
    list_filter = ("platform",)


@admin.register(CatalogProblem)
class CatalogProblemAdmin(admin.ModelAdmin):
    list_display = ("platform", "external_id", "title", "level", "rating", "solved_count")
    list_filter = ("platform", "level")
    search_fields = ("external_id", "title")
