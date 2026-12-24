from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/learn/", include("learning.urls")),
    path("api/integrations/", include("integrations.urls")),
    path("api/notifications/", include("notifications.urls")),
    path("api/", include("core.urls")),
]
