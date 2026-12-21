from django.urls import path

from .views import LessonDetailView, LessonReadView, MyPointsView, TrackDetailView, TrackListView

urlpatterns = [
    path("tracks/", TrackListView.as_view(), name="learn-tracks"),
    path("tracks/<slug:slug>/", TrackDetailView.as_view(), name="learn-track"),
    path("lessons/<slug:slug>/", LessonDetailView.as_view(), name="learn-lesson"),
    path("lessons/<slug:slug>/read/", LessonReadView.as_view(), name="learn-lesson-read"),
    path("me/points/", MyPointsView.as_view(), name="learn-my-points"),
]
