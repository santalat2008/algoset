from django.contrib import admin

from .models import Lesson, LessonProblem, Module, PointsLedger, Solve, Track, UserLessonState


class LessonProblemInline(admin.TabularInline):
    model = LessonProblem
    extra = 0
    autocomplete_fields = ["problem"]


@admin.register(Track)
class TrackAdmin(admin.ModelAdmin):
    list_display = ("slug", "title", "order", "requires_track", "is_published")


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ("slug", "track", "order", "title")
    list_filter = ("track",)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ("slug", "title", "module", "order", "is_published", "updated_at")
    list_filter = ("module__track", "is_published")
    search_fields = ("slug", "title")
    readonly_fields = ("body_html", "source_path", "updated_at")
    inlines = [LessonProblemInline]


@admin.register(UserLessonState)
class UserLessonStateAdmin(admin.ModelAdmin):
    list_display = ("user", "lesson", "read_at", "completed_at")
    list_filter = ("lesson__module__track",)
    search_fields = ("user__username", "lesson__slug")


@admin.register(Solve)
class SolveAdmin(admin.ModelAdmin):
    list_display = ("user", "problem", "external_problem", "points", "solved_at")
    search_fields = ("user__username",)


@admin.register(PointsLedger)
class PointsLedgerAdmin(admin.ModelAdmin):
    list_display = ("user", "delta", "reason", "created_at")
    search_fields = ("user__username", "reason")
