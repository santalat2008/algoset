from django.contrib import admin

from .models import NotificationLog, NotificationPreference


@admin.register(NotificationPreference)
class NotificationPreferenceAdmin(admin.ModelAdmin):
    list_display = ("user", "contest_reminders", "remind_minutes_before", "telegram_linked_at")
    search_fields = ("user__username",)
    exclude = ("telegram_link_code",)


@admin.register(NotificationLog)
class NotificationLogAdmin(admin.ModelAdmin):
    list_display = ("user", "contest", "channel", "ok", "sent_at")
    list_filter = ("channel", "ok")
