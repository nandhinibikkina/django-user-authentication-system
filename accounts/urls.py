from django.urls import path
from . import views

app_name = "accounts"

urlpatterns = [
    path("", views.auth_page, name="auth"),
    path("account/", views.account_page, name="account"),
    path("logout/", views.logout_view, name="logout"),
]
