from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views.generic import CreateView


class SignUpView(UserCreationForm):
    model = CreateView
    template_name = "contas/signup.html"