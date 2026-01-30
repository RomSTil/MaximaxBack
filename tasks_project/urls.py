from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("counter/", include("pagecounter.urls")),
    path("guestbook/", include("guestbook.urls")),
    path("shipquote/", include("shipquote.urls")),
    path("api/", include("catalogapi.urls")),
]
