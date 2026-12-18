from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

app_name = "contas"
from .views import SignUpView
urlpatterns = [
    path("login/",LoginView.as_view(template_name="contas/login.html")),
    path("logout/", LogoutView.as_view(template_name="contas/login.html")),
    path("cadastro/", SignUpView.as_view(template_name="contas/signup.html")),
]