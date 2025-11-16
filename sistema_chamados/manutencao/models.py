from django.db import models

from django.db import models
from django.utils import timezone

class Chamado(models.Model):
    # Opções de Status
    STATUS_CHOICES = (
        ('ABERTO', 'Aberto'),
        ('EM_ANDAMENTO', 'Em Andamento'),
        ('CONCLUIDO', 'Concluído'),
        ('CANCELADO', 'Cancelado'),
    )

    # Opções de Setor
    SETOR_CHOICES = (
        ('TI', 'TI (Tecnologia da Informação)'),
        ('PREDIAL', 'Manutenção Predial'),
        ('LIMPEZA', 'Limpeza'),
        ('LABORATORIO', 'Equipamentos de Laboratório'),
        ('OUTRO', 'Outro'),
    )

    # Campos do Chamado
    titulo = models.CharField(max_length=100, verbose_name="Título do Chamado")
    descricao = models.TextField(verbose_name="Descrição Detalhada do Problema")
    solicitante = models.CharField(max_length=100, verbose_name="Nome do Solicitante")
    setor_alvo = models.CharField(max_length=20, choices=SETOR_CHOICES, default='PREDIAL', verbose_name="Setor Responsável")
    
    # Rastreamento
    data_abertura = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ABERTO')
    
    # Campo opcional para a equipe de manutenção
    observacoes_tecnicas = models.TextField(blank=True, null=True, verbose_name="Observações da Equipe de Manutenção")

    class Meta:
        verbose_name = "Chamado de Manutenção"
        verbose_name_plural = "Chamados de Manutenção"
        ordering = ['-data_abertura'] # Ordena do mais novo para o mais antigo

    def __str__(self):
        return f"Chamado #{self.pk} - {self.titulo} ({self.status})"
