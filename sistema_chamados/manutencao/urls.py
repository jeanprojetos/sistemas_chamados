from django.urls import path
from . import views

urlpatterns = [
    # URL principal que lista todos os chamados
    path('', views.lista_chamados, name='lista_chamados'), 
    
    # URL para criar um novo chamado (acessado pelo funcionário)
    path('novo/', views.criar_chamado, name='criar_chamado'),
    
    # URL para ver detalhes e atualizar (acessado pela equipe de manutenção)
    path('<int:pk>/', views.detalhe_e_atualizacao, name='detalhe_e_atualizacao'),
]