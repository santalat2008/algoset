from django.urls import path

from .views import PreferenceView, TelegramLinkView, TelegramWebhookView

urlpatterns = [
    path("preferences/", PreferenceView.as_view(), name="notifications-preferences"),
    path("telegram/", TelegramLinkView.as_view(), name="notifications-telegram"),
    path("telegram/webhook/<str:secret>/", TelegramWebhookView.as_view(), name="notifications-telegram-webhook"),
]
