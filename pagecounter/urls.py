from django.urls import path
from .views import counter_page

app_name = "pagecounter"

urlpatterns = [
    path("", counter_page, name="counter"),
]
