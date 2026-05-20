from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.contrib.messages import constants
from django.contrib import messages
from django.contrib.auth import authenticate
from django.contrib import auth
from .models import Pacientes


def cadastro(request):
    if request.method == 'GET':
        return render(request, 'cadastro.html')
    elif request.method == 'POST':
        username = request.POST.get('username')
        senha = request.POST.get('senha')
        confirmar_senha = request.POST.get('confirmar_senha')

        if senha != confirmar_senha:
            messages.add_message(
                request,
                constants.ERROR,
                'Senha e confirmar senha não são iguais',
            )
            return redirect('cadastro')

        if len(senha) < 6:
            messages.add_message(
                request,
                constants.ERROR,
                'Sua senha deve ter pelo meno 6 caracteres.',
            )
            return redirect('cadastro')

        if User.objects.filter(username=username).exists():
            messages.add_message(
                request,
                constants.ERROR,
                'Já existe um usuário com esse username.',
            )
            return redirect('cadastro')

        User.objects.create_user(username=username, password=senha)

        return redirect('login')


def login(request):
    if request.method == 'GET':
        return render(request, 'login.html')
    elif request.method == 'POST':
        username = request.POST.get('username')
        senha = request.POST.get('senha')

        user = authenticate(request, username=username, password=senha)
        if user:
            auth.login(request, user)
            return redirect('pacientes')

        messages.add_message(
            request, constants.ERROR, 'Username ou senha inválidos'
        )
        return redirect('login')


def pacientes(request):
    if request.method == 'GET':
        pacientes = Pacientes.objects.all()
        return render(request, 'pacientes.html', {'pacientes': pacientes})
    elif request.method == 'POST':
        foto = request.FILES.get('foto')
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')

        paciente = Pacientes(
            foto=foto,
            nome=nome,
            descricao=descricao,
            cpf=request.POST.get('cpf', ''),
            escola_origem=request.POST.get('escola_origem', ''),
            responsavel_legal=request.POST.get('responsavel_legal', ''),
            etapa_ensino=request.POST.get('etapa_ensino', ''),
        )
        data_nascimento = request.POST.get('data_nascimento', '')
        if data_nascimento:
            paciente.data_nascimento = data_nascimento

        paciente.save()

        return redirect('pacientes')


def dashboard_cmae(request):
    from fila.models import FilaEspera
    from consultas.models import Gravacoes
    import datetime
    from django.db.models import Count

    hoje = datetime.date.today()
    inicio_semana = hoje - datetime.timedelta(days=hoje.weekday())

    fila_por_especialidade = (
        FilaEspera.objects
        .filter(status="aguardando")
        .values("especialidade")
        .annotate(total=Count("id"))
        .order_by("-total")
    )
    # Calcula max para a barra de progresso relativa
    max_fila = max((item["total"] for item in fila_por_especialidade), default=1)

    contexto = {
        "total_alunos": Pacientes.objects.filter(ativo=True).count(),
        "total_fila": FilaEspera.objects.filter(status="aguardando").count(),
        "sessoes_semana": Gravacoes.objects.filter(data__date__gte=inicio_semana).count(),
        "fila_por_especialidade": fila_por_especialidade,
        "max_fila": max_fila,
        "ultimas_sessoes": Gravacoes.objects.select_related("paciente").order_by("-data")[:5],
    }
    return render(request, 'dashboard_cmae.html', contexto)
