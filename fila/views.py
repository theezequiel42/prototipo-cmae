import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from .models import FilaEspera
from usuarios.models import Pacientes


@login_required
def fila_lista(request):
    """Lista da fila de espera com filtros por especialidade e status."""
    especialidade_filtro = request.GET.get("especialidade", "")
    status_filtro = request.GET.get("status", "aguardando")

    fila = FilaEspera.objects.select_related("aluno").all()
    if especialidade_filtro:
        fila = fila.filter(especialidade=especialidade_filtro)
    if status_filtro:
        fila = fila.filter(status=status_filtro)

    contadores = (
        FilaEspera.objects
        .filter(status="aguardando")
        .values("especialidade")
        .annotate(total=Count("id"))
        .order_by("especialidade")
    )
    contadores_dict = {c["especialidade"]: c["total"] for c in contadores}

    # Garante que todas as especialidades aparecem nos contadores (mesmo com zero)
    contadores_completo = {}
    for valor, label in FilaEspera.ESPECIALIDADE_CHOICES:
        contadores_completo[valor] = {"label": label, "total": contadores_dict.get(valor, 0)}

    contexto = {
        "fila": fila,
        "especialidade_filtro": especialidade_filtro,
        "status_filtro": status_filtro,
        "especialidades": FilaEspera.ESPECIALIDADE_CHOICES,
        "status_opcoes": FilaEspera.STATUS_CHOICES,
        "contadores": contadores_completo,
        "total_aguardando": FilaEspera.objects.filter(status="aguardando").count(),
    }
    return render(request, "fila/fila_lista.html", contexto)


@login_required
def fila_adicionar(request):
    """Adiciona aluno à fila de espera."""
    if request.method == "POST":
        aluno_id = request.POST.get("aluno_id")
        aluno = get_object_or_404(Pacientes, id=aluno_id)
        FilaEspera.objects.create(
            aluno=aluno,
            especialidade=request.POST.get("especialidade"),
            prioridade=request.POST.get("prioridade", "baixa"),
            justificativa_prioridade=request.POST.get("justificativa_prioridade", ""),
            eh_vulnerabilidade=request.POST.get("eh_vulnerabilidade") == "on",
            escola_origem=request.POST.get("escola_origem", aluno.escola_origem),
            observacoes=request.POST.get("observacoes", ""),
        )
        return redirect("fila_lista")

    alunos = Pacientes.objects.filter(ativo=True).order_by("nome")
    return render(request, "fila/fila_adicionar.html", {
        "alunos": alunos,
        "especialidades": FilaEspera.ESPECIALIDADE_CHOICES,
        "prioridades": FilaEspera.PRIORIDADE_CHOICES,
    })


@login_required
def fila_atualizar_status(request, fila_id):
    """Atualiza o status de um registro na fila."""
    entrada = get_object_or_404(FilaEspera, id=fila_id)
    if request.method == "POST":
        novo_status = request.POST.get("status")
        entrada.status = novo_status
        if novo_status in ("encerrado", "desligado_faltas", "em_atendimento"):
            entrada.data_saida_fila = datetime.datetime.now()
        entrada.save()
    return redirect("fila_lista")
