"""Learning path: Track -> Module -> Lesson -> LessonProblem, plus per-user progress.

Lessons are authored as Markdown in ``content/uz`` and imported with
``manage.py import_content``. Progress is computed on the server:

* a lesson is *completed* when the user has read it and solved every
  required problem of the lesson;
* a lesson is *unlocked* when it is the first lesson of an unlocked track,
  or when the previous lesson of the same track is completed;
* a track is unlocked when its prerequisite track (if any) is fully completed.
"""

from django.conf import settings
from django.db import models
from django.db.models import Q


class Track(models.Model):
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default="")
    icon = models.CharField(max_length=50, default="code")
    order = models.PositiveIntegerField(default=0)
    requires_track = models.ForeignKey(
        "self", null=True, blank=True, on_delete=models.SET_NULL, related_name="unlocks_tracks",
        help_text="This track opens only after the given track is fully completed.",
    )
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Module(models.Model):
    track = models.ForeignKey(Track, on_delete=models.CASCADE, related_name="modules")
    slug = models.SlugField(unique=True)
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["track__order", "order", "id"]

    def __str__(self):
        return f"{self.track.slug}: {self.order}. {self.title}"


class Lesson(models.Model):
    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name="lessons")
    slug = models.SlugField(unique=True, max_length=100)
    title = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)
    body_md = models.TextField(blank=True, default="")
    body_html = models.TextField(blank=True, default="")
    source_path = models.CharField(max_length=300, blank=True, default="")
    is_published = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["module__track__order", "module__order", "order", "id"]

    @property
    def track(self) -> Track:
        return self.module.track

    def __str__(self):
        return self.title


class LessonProblem(models.Model):
    """A problem attached to a lesson. Required ones gate the next lesson."""

    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="lesson_problems")
    problem = models.ForeignKey("core.Problem", null=True, blank=True, on_delete=models.CASCADE, related_name="lesson_links")
    external_problem = models.ForeignKey(
        "integrations.ExternalProblem", null=True, blank=True, on_delete=models.CASCADE, related_name="lesson_links"
    )
    order = models.PositiveIntegerField(default=0)
    is_required = models.BooleanField(default=True)

    class Meta:
        ordering = ["order", "id"]
        constraints = [
            models.CheckConstraint(
                condition=(Q(problem__isnull=False, external_problem__isnull=True) | Q(problem__isnull=True, external_problem__isnull=False)),
                name="lessonproblem_exactly_one_target",
            ),
            models.UniqueConstraint(fields=["lesson", "problem"], condition=Q(problem__isnull=False), name="uniq_lesson_internal_problem"),
            models.UniqueConstraint(fields=["lesson", "external_problem"], condition=Q(external_problem__isnull=False), name="uniq_lesson_external_problem"),
        ]

    def __str__(self):
        target = self.problem or self.external_problem
        return f"{self.lesson.slug} -> {target} ({'required' if self.is_required else 'bonus'})"


class UserLessonState(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="lesson_states")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="user_states")
    read_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "lesson"], name="uniq_user_lesson_state")]


class Solve(models.Model):
    """First accepted solution of a problem by a user. Points are granted exactly once, here."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="solves")
    problem = models.ForeignKey("core.Problem", null=True, blank=True, on_delete=models.CASCADE, related_name="solves")
    external_problem = models.ForeignKey(
        "integrations.ExternalProblem", null=True, blank=True, on_delete=models.CASCADE, related_name="solves"
    )
    points = models.PositiveIntegerField(default=0)
    solved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-solved_at"]
        constraints = [
            models.UniqueConstraint(fields=["user", "problem"], condition=Q(problem__isnull=False), name="uniq_user_internal_solve"),
            models.UniqueConstraint(fields=["user", "external_problem"], condition=Q(external_problem__isnull=False), name="uniq_user_external_solve"),
            models.CheckConstraint(
                condition=(Q(problem__isnull=False, external_problem__isnull=True) | Q(problem__isnull=True, external_problem__isnull=False)),
                name="solve_exactly_one_target",
            ),
        ]


class PointsLedger(models.Model):
    """Auditable record of every points change."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="points_ledger")
    delta = models.IntegerField()
    reason = models.CharField(max_length=200)
    solve = models.OneToOneField(Solve, null=True, blank=True, on_delete=models.SET_NULL, related_name="ledger_entry")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
