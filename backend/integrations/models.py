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
