from django.forms import ModelForm
from django.core.exceptions import ValidationError
from django.forms import inlineformset_factory



from .models import Integrante, Projeto

class ProjetoForm(ModelForm):
    class Meta:
         model = Projeto
         fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]



