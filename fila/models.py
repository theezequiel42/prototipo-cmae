import datetime
from django.db import models
from usuarios.models import Pacientes


class FilaEspera(models.Model):
    ESPECIALIDADE_CHOICES = [
        ("psicologia", "Psicologia"),
        ("psicopedagogia", "Psicopedagogia"),
        ("fonoaudiologia", "Fonoaudiologia"),
        ("terapia_ocupacional", "Terapia Ocupacional"),
        ("estimulacao_precoce", "Estimulação Precoce"),
        ("servico_social", "Serviço Social"),
        ("aee_infantil", "AEE — Educação Infantil"),
        ("aee_fundamental", "AEE — Ensino Fundamental"),
        ("psiquiatria", "Psiquiatria"),
    ]
    STATUS_CHOICES = [
        ("aguardando", "Aguardando"),
        ("em_atendimento", "Em Atendimento"),
        ("encerrado", "Encerrado"),
        ("desligado_faltas", "Desligado por Faltas"),
    ]
    PRIORIDADE_CHOICES = [
        ("baixa", "Baixa"),
        ("media", "Média"),
        ("alta", "Alta — Urgência"),
    ]

    aluno = models.ForeignKey(Pacientes, on_delete=models.CASCADE, related_name="fila_espera", verbose_name="Aluno")
    especialidade = models.CharField(max_length=40, choices=ESPECIALIDADE_CHOICES, verbose_name="Especialidade Solicitada")
    data_entrada_fila = models.DateTimeField(auto_now_add=True, verbose_name="Data de Entrada na Fila")
    data_saida_fila = models.DateTimeField(null=True, blank=True, verbose_name="Data de Saída da Fila")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="aguardando", verbose_name="Status")
    prioridade = models.CharField(max_length=10, choices=PRIORIDADE_CHOICES, default="baixa", verbose_name="Prioridade")
    justificativa_prioridade = models.TextField(blank=True, verbose_name="Justificativa da Prioridade")
    eh_vulnerabilidade = models.BooleanField(default=False, verbose_name="Situação de Vulnerabilidade")
    escola_origem = models.CharField(max_length=120, blank=True, verbose_name="Escola de Origem")
    observacoes = models.TextField(blank=True, verbose_name="Observações do Encaminhamento")
    numero_protocolo = models.CharField(max_length=20, blank=True, verbose_name="Nº Protocolo")

    class Meta:
        verbose_name = "Fila de Espera"
        verbose_name_plural = "Fila de Espera"
        ordering = ["prioridade", "data_entrada_fila"]

    def __str__(self):
        return f"{self.aluno.nome} — {self.get_especialidade_display()} ({self.get_status_display()})"

    def save(self, *args, **kwargs):
        if not self.numero_protocolo:
            self.numero_protocolo = f"CMAE-{datetime.datetime.now().strftime('%Y%m%d%H%M%S')}"
        super().save(*args, **kwargs)

    @property
    def dias_na_fila(self):
        hoje = datetime.date.today()
        return (hoje - self.data_entrada_fila.date()).days
