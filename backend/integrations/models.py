from django.db import models


class Platform(models.TextChoices):
    CODEFORCES = "codeforces", "Codeforces"
    LEETCODE = "leetcode", "LeetCode"
    ROBOCONTEST = "robocontest", "Robocontest"


class ExternalProblem(models.Model):
    """A problem hosted on another platform. Solved there, verified here through its API."""

    platform = models.CharField(max_length=20, choices=Platform.choices)
    external_id = models.CharField(max_length=100, help_text="Codeforces: '4A'; LeetCode: title slug; Robocontest: problem id")
    title = models.CharField(max_length=300)
    url = models.URLField(max_length=500)
    difficulty = models.CharField(max_length=20, blank=True, default="", help_text="Easy/Medium/Hard (LeetCode) or empty")
    rating = models.PositiveIntegerField(null=True, blank=True, help_text="Codeforces problem rating, if known")
    tags = models.JSONField(default=list, blank=True)
    hint_uz = models.TextField(blank=True, default="")

    class Meta:
        ordering = ["platform", "external_id"]
        constraints = [models.UniqueConstraint(fields=["platform", "external_id"], name="uniq_external_problem")]

    def __str__(self):
        return f"{self.get_platform_display()} {self.external_id}: {self.title}"


class LinkedAccount(models.Model):
    """A user's account on an external platform. Counts only after ownership is verified."""

    class Status(models.TextChoices):
        PENDING = "pending", "Pending verification"
        VERIFIED = "verified", "Verified"

    user = models.ForeignKey("core.User", on_delete=models.CASCADE, related_name="linked_accounts")
    platform = models.CharField(max_length=20, choices=Platform.choices)
    handle = models.CharField(max_length=100)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    verification_token = models.CharField(max_length=64, blank=True, default="")
    verification_started_at = models.DateTimeField(null=True, blank=True)
    verified_at = models.DateTimeField(null=True, blank=True)

    rating = models.IntegerField(null=True, blank=True)
    max_rating = models.IntegerField(null=True, blank=True)
    rated_contests = models.PositiveIntegerField(default=0)
    solved_count = models.PositiveIntegerField(null=True, blank=True)
    solved_ids = models.JSONField(default=list, blank=True, help_text="Problem ids accepted on the platform")
    last_synced_at = models.DateTimeField(null=True, blank=True)
    last_error = models.CharField(max_length=300, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["platform"]
        constraints = [
            models.UniqueConstraint(fields=["user", "platform"], name="uniq_user_platform_account"),
            models.UniqueConstraint(
                fields=["platform", "handle"], condition=models.Q(status="verified"), name="uniq_verified_handle"
            ),
        ]

    @property
    def is_verified(self) -> bool:
        return self.status == self.Status.VERIFIED

    def __str__(self):
        return f"{self.user} @ {self.platform}:{self.handle} ({self.status})"


class ExternalContest(models.Model):
    """Upcoming contest on an external platform (synced periodically)."""

    platform = models.CharField(max_length=20, choices=Platform.choices)
    external_id = models.CharField(max_length=100)
    name = models.CharField(max_length=300)
    start_time = models.DateTimeField(db_index=True)
    duration_seconds = models.PositiveIntegerField(default=0)
    url = models.URLField(max_length=500)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["start_time"]
        constraints = [models.UniqueConstraint(fields=["platform", "external_id"], name="uniq_external_contest")]

    def __str__(self):
        return f"{self.get_platform_display()}: {self.name}"


class CatalogProblem(models.Model):
    """The public problem list of a platform, synced daily: metadata and a link only, never statements.

    Separate from ExternalProblem on purpose: curated lesson problems give points, the catalog does not,
    so linking an account with a long history cannot flood the leaderboard.
    """

    class Level(models.TextChoices):
        EASY = "easy", "Oson"
        MEDIUM = "medium", "O'rtacha"
        HARD = "hard", "Qiyin"

    platform = models.CharField(max_length=20, choices=Platform.choices)
    external_id = models.CharField(max_length=100)
    title = models.CharField(max_length=300)
    url = models.URLField(max_length=500)
    level = models.CharField(max_length=10, choices=Level.choices, blank=True, default="")
    rating = models.PositiveIntegerField(null=True, blank=True)
    tags = models.JSONField(default=list, blank=True)
    solved_count = models.PositiveIntegerField(default=0, help_text="Accepted count reported by the platform")

    class Meta:
        ordering = ["-solved_count", "external_id"]
        constraints = [models.UniqueConstraint(fields=["platform", "external_id"], name="uniq_catalog_problem")]
        indexes = [models.Index(fields=["platform", "level", "-solved_count"], name="catalog_browse_idx")]

    def __str__(self):
        return f"{self.get_platform_display()} {self.external_id}: {self.title}"
