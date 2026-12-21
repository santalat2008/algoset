from django.conf import settings
from django.db import models


def default_platforms():
    return ["codeforces", "leetcode"]


class NotificationPreference(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notification_pref")
    telegram_chat_id = models.CharField(max_length=40, blank=True, default="")
    telegram_link_code = models.CharField(max_length=40, blank=True, default="", db_index=True)
    telegram_linked_at = models.DateTimeField(null=True, blank=True)
    contest_reminders = models.BooleanField(default=True)
    remind_minutes_before = models.PositiveIntegerField(default=60)
    platforms = models.JSONField(default=default_platforms, blank=True)

    @property
    def telegram_linked(self) -> bool:
        return bool(self.telegram_chat_id)

    def __str__(self):
        return f"Notifications for {self.user}"


class NotificationLog(models.Model):
    """One row per delivered reminder: guarantees a user is notified about a contest at most once per channel."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="notification_logs")
    contest = models.ForeignKey("integrations.ExternalContest", on_delete=models.CASCADE, related_name="notification_logs")
    channel = models.CharField(max_length=20, default="telegram")
    sent_at = models.DateTimeField(auto_now_add=True)
    ok = models.BooleanField(default=True)
    error = models.CharField(max_length=300, blank=True, default="")

    class Meta:
        ordering = ["-sent_at"]
        constraints = [models.UniqueConstraint(fields=["user", "contest", "channel"], name="uniq_contest_reminder")]
