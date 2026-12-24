from django.urls import path

from . import views

urlpatterns = [
    path("platforms/", views.PlatformListView.as_view(), name="integrations-platforms"),
    path("accounts/", views.AccountListView.as_view(), name="integrations-accounts"),
    path("accounts/<str:platform>/", views.AccountDetailView.as_view(), name="integrations-account"),
    path("accounts/<str:platform>/verify/", views.AccountVerifyView.as_view(), name="integrations-account-verify"),
    path("accounts/<str:platform>/sync/", views.AccountSyncView.as_view(), name="integrations-account-sync"),
    path("problems/<int:pk>/check/", views.ExternalProblemCheckView.as_view(), name="integrations-problem-check"),
    path("catalog/", views.CatalogView.as_view(), name="integrations-catalog"),
    path("ratings/me/", views.MyRatingView.as_view(), name="integrations-my-rating"),
    path("contests/upcoming/", views.UpcomingContestsView.as_view(), name="integrations-upcoming-contests"),
    path("ratings/leaderboard/", views.LeaderboardView.as_view(), name="integrations-leaderboard"),
]
