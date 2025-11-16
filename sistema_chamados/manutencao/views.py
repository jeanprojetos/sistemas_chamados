from django.shortcuts import render

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Chamado
from .forms import ChamadoForm, StatusUpdateForm

# 1. Visão para listar todos os chamados
def lista_chamados(request):
    chamados = Chamado.objects.all()
    context = {'chamados': chamados}
    return render(request, 'manutencao/lista_chamados.html', context)

# 2. Visão para criar um novo chamado (Funcionário)
def criar_chamado(request):
    if request.method == 'POST':
        form = ChamadoForm(request.POST)
        if form.is_valid():
            chamado = form.save()
            messages.success(request, f'Chamado "{chamado.titulo}" registrado com sucesso! Seu número é #{chamado.pk}')
            return redirect('lista_chamados') # Redireciona para a lista
    else:
        form = ChamadoForm()
        
    context = {'form': form}
    return render(request, 'manutencao/criar_chamado.html', context)

# 3. Visão para detalhar e atualizar o status (Equipe de Manutenção)
def detalhe_e_atualizacao(request, pk):
    chamado = get_object_or_404(Chamado, pk=pk)
    
    # Permite à equipe de manutenção atualizar status e observações
    if request.method == 'POST':
        form = StatusUpdateForm(request.POST, instance=chamado)
        if form.is_valid():
            form.save()
            messages.info(request, f'Status do Chamado #{chamado.pk} atualizado para **{chamado.get_status_display()}**.')
            return redirect('detalhe_e_atualizacao', pk=pk)
    else:
        # Preenche o formulário de atualização com os dados atuais do chamado
        update_form = StatusUpdateForm(instance=chamado)
    
    context = {
        'chamado': chamado,
        'update_form': update_form
    }
    return render(request, 'manutencao/detalhe_e_atualizacao.html', context)
