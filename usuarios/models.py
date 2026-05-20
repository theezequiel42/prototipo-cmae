from django.db import models


class Pacientes(models.Model):
    nome = models.CharField(max_length=64)
    descricao = models.TextField()
    foto = models.ImageField(upload_to='fotos')
    ativo = models.BooleanField(default=True)
    telefone = models.CharField(max_length=15, null=True, blank=True)
    # Campos CMAE — Synapse EduCare
    cpf = models.CharField(max_length=14, blank=True, verbose_name="CPF")
    data_nascimento = models.DateField(null=True, blank=True, verbose_name="Data de Nascimento")
    escola_origem = models.CharField(max_length=120, blank=True, verbose_name="Escola de Origem")
    responsavel_legal = models.CharField(max_length=120, blank=True, verbose_name="Responsável Legal")
    etapa_ensino = models.CharField(
        max_length=40,
        blank=True,
        choices=[
            ("educacao_infantil", "Educação Infantil"),
            ("fundamental_inicial", "Ensino Fundamental — Anos Iniciais"),
            ("fundamental_final", "Ensino Fundamental — Anos Finais"),
        ],
        verbose_name="Etapa de Ensino"
    )

    def __str__(self):
        return self.nome
