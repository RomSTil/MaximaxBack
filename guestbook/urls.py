from django.urls import path
from .views import guestbook_page

app_name = "guestbook"

urlpatterns = [
    path("", guestbook_page, name="home"),
]
