from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path("", views.home_view, name="home"),
    path("register/", views.register_view, name="register"),
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="accounts/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("dashboard/", views.dashboard_view, name="dashboard"),
    path("team/", views.team_view, name="team"),
    path("deals/", views.placeholder_view, {"section_title": "Сделки"}, name="deals"),
    path("tasks/", views.placeholder_view, {"section_title": "Задачи"}, name="tasks"),
    path("chat/", views.placeholder_view, {"section_title": "Чат"}, name="chat"),
    path("analytics/", views.placeholder_view, {"section_title": "Аналитика"}, name="analytics"),
    path("ai/", views.placeholder_view, {"section_title": "AI-ассистент"}, name="ai"),
]
