from django import forms
from .models import Chamado

class ChamadoForm(forms.ModelForm):
    """
    Formulário usado pelos funcionários para criar um novo chamado.
    """
    class Meta:
        model = Chamado
        fields = ['titulo', 'descricao', 'solicitante', 'setor_alvo']
        # Adicione widgets para melhorar a interface, se desejar
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
        }

class StatusUpdateForm(forms.ModelForm):
    """
    Formulário simples usado pela equipe de manutenção para atualizar status e observações.
    """
    class Meta:
        model = Chamado
        fields = ['status', 'observacoes_tecnicas']
        widgets = {
            'observacoes_tecnicas': forms.Textarea(attrs={'rows': 3}),
        }