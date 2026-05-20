from django.contrib import admin
from .models import FilaEspera


@admin.register(FilaEspera)
class FilaEsperaAdmin(admin.ModelAdmin):
    list_display = ('numero_protocolo', 'aluno', 'especialidade', 'prioridade', 'status', 'data_entrada_fila', 'eh_vulnerabilidade')
    list_filter = ('especialidade', 'status', 'prioridade', 'eh_vulnerabilidade')
    search_fields = ('aluno__nome', 'numero_protocolo', 'escola_origem')
    ordering = ('prioridade', 'data_entrada_fila')
