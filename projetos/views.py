from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView

# Tire o # da linha abaixo depois de criar o ProjetoForm e o IntegranteFormSet:
# from .forms import IntegranteFormSet, ProjetoForm
from .models import Projeto
from .forms import ProjetoForm


class ProjetoListView(ListView):
    model = Projeto
    template_name = "projetos/index.html"

class ProjetoDetailView(DetailView):
    model = Projeto
    template_name = "projetos/projeto_detail.html"

class ProjetoCreateView(CreateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"
    success_url = reverse_lazy("projetos:index")

class ProjetoUpdateView(UpdateView):
    model = Projeto
    form_class = ProjetoForm
    template_name = "projetos/projeto_form.html"
    success_url = reverse_lazy("projetos:index")

class ProjetoDeleteView(DeleteView):
    model = Projeto
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")
