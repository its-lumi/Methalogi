from django.contrib.auth import views as auth_views
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("question/<int:order>/", views.question, name="question"),
    path("done/", views.done, name="done"),
    path("login/", auth_views.LoginView.as_view(template_name="puzzles/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("signup/", views.signup, name="signup"),
]
