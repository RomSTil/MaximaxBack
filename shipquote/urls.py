from django.urls import path
from .views import page, api_quote

app_name = "shipquote"

urlpatterns = [
    path("", page, name="page"),
    path("api/quote/", api_quote, name="api_quote"),
]
