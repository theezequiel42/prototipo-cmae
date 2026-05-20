from django.db import models
from usuarios.models import Pacientes

# Create your models here.
class Gravacoes(models.Model):
    video = models.FileField(upload_to='gravacoes')
    data = models.DateTimeField()
    transcrever = models.BooleanField(default=False)
    paciente = models.ForeignKey(Pacientes, on_delete=models.DO_NOTHING)
    humor = models.IntegerField(default=0)
    transcricao = models.TextField()
    resumo = models.JSONField(default=list, blank=True)
    segmentos = models.JSONField(default=list, blank=True)
    # Campos CMAE — Synapse EduCare
    especialidade = models.CharField(
        max_length=40,
        blank=True,
        choices=[
            ("psicologia", "Psicologia"),
            ("psicopedagogia", "Psicopedagogia"),
            ("fonoaudiologia", "Fonoaudiologia"),
            ("terapia_ocupacional", "Terapia Ocupacional"),
            ("estimulacao_precoce", "Estimulação Precoce"),
            ("servico_social", "Serviço Social"),
            ("aee_infantil", "AEE — Educação Infantil"),
            ("aee_fundamental", "AEE — Ensino Fundamental"),
            ("psiquiatria", "Psiquiatria"),
        ],
        verbose_name="Especialidade"
    )
    tipo_atendimento = models.CharField(
        max_length=40,
        blank=True,
        choices=[
            ("triagem", "Triagem"),
            ("avaliacao", "Avaliação Formal"),
            ("atendimento_continuo", "Atendimento Contínuo"),
            ("aee", "AEE"),
            ("estimulacao_precoce", "Estimulação Precoce"),
            ("devolutiva", "Devolutiva"),
            ("reuniao_familia", "Reunião com Família"),
        ],
        verbose_name="Tipo de Atendimento"
    )
    indicador_progresso = models.CharField(
        max_length=30,
        blank=True,
        choices=[
            ("evolucao_positiva", "Evolução Positiva"),
            ("estavel", "Estável"),
            ("regressao", "Regressão"),
            ("nao_avaliado", "Não Avaliado"),
        ],
        verbose_name="Indicador de Progresso"
    )
    objetivos_sessao = models.TextField(blank=True, verbose_name="Objetivos da Sessão")
    atividades_realizadas = models.TextField(blank=True, verbose_name="Atividades Realizadas")
    resposta_do_aluno = models.TextField(blank=True, verbose_name="Resposta e Comportamento do Aluno")
    objetivos_proxima_sessao = models.TextField(blank=True, verbose_name="Objetivos para a Próxima Sessão")
    ia_revisada_pelo_profissional = models.BooleanField(default=False, verbose_name="Conteúdo de IA revisado pelo profissional")


class DataTreinamento(models.Model):
    recording = models.ForeignKey(Gravacoes, on_delete=models.DO_NOTHING)
    text = models.TextField()


class Pergunta(models.Model):
    data_treinamento = models.ManyToManyField(DataTreinamento, null=True, blank=True)
    pergunta = models.TextField()

    def __str__(self):
        return self.pergunta
