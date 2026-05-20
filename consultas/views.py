from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse, StreamingHttpResponse, JsonResponse
from usuarios.models import Pacientes
from .models import Gravacoes, Pergunta, DataTreinamento
from django.urls import reverse
from .agents import RAGContext
from django.views.decorators.csrf import csrf_exempt
from django.contrib.humanize.templatetags.humanize import naturaltime
from .wrapper_evolutionapi import BaseEvolutionAPI, SendMessage

def consultas(request, id):
    paciente = get_object_or_404(Pacientes, id=id)
    if request.method == 'GET':
        gravacoes = Gravacoes.objects.filter(paciente__id=id).order_by('data')
        datas = [naturaltime(item['data']) for item in gravacoes.values('data')]
        humores = [item['humor'] for item in gravacoes.values('humor')]

        return render(
            request,
            'consultas.html',
            {'paciente': paciente, 'gravacoes': gravacoes, 'datas': datas, 'humores': humores},
        )
    elif request.method == 'POST':
        arquivo = request.FILES.get('gravacao')
        data = request.POST.get('data')
        transcript = request.POST.get('transcript') == 'on'

        gravacao = Gravacoes(
            video=arquivo,
            data=data,
            transcrever=transcript,
            paciente=paciente,
            especialidade=request.POST.get('especialidade', ''),
            tipo_atendimento=request.POST.get('tipo_atendimento', ''),
            indicador_progresso=request.POST.get('indicador_progresso', ''),
            objetivos_sessao=request.POST.get('objetivos_sessao', ''),
            atividades_realizadas=request.POST.get('atividades_realizadas', ''),
            resposta_do_aluno=request.POST.get('resposta_do_aluno', ''),
            objetivos_proxima_sessao=request.POST.get('objetivos_proxima_sessao', ''),
        )
        gravacao.save()

        return redirect(reverse('consultas', kwargs={'id': id}))

@csrf_exempt
def stream_response(request, id):
    id_pergunta = request.POST.get('id_pergunta')
    return StreamingHttpResponse(RAGContext().retrieval(id_pergunta, id))

@csrf_exempt
def chat(request, id):
    if request.method == 'GET':
        paciente = get_object_or_404(Pacientes, id=id)
        return render(request, 'chat.html', {'paciente': paciente})
    elif request.method == 'POST':
        pergunta_user = request.POST.get('pergunta')
        pergunta = Pergunta(
            pergunta=pergunta_user
        )
        pergunta.save()

        return JsonResponse({'id': pergunta.id})


def gravacao(request, id):
    gravacao = get_object_or_404(Gravacoes, id=id)
    return render(request, 'gravacao.html', {'gravacao': gravacao})


def ver_referencias(request, id):
    pergunta = get_object_or_404(Pergunta, id=id)
    data_treinamento = pergunta.data_treinamento.all()
    gravacoes = Gravacoes.objects.filter(datatreinamento__in=data_treinamento)

    return render(request, 'ver_referencias.html', {'pergunta': pergunta, 'data_treinamento': data_treinamento, 'gravacoes': gravacoes})


def send_message(request, id):
    gravacao = get_object_or_404(Gravacoes, id=id)
    for g in gravacao.resumo:
        SendMessage().send_message('arcane2', {"number": gravacao.paciente.telefone, "textMessage": {"text": g}})
    return redirect(f'/consultas/gravacao/{id}')


def marcar_revisado(request, id):
    """Alterna o flag ia_revisada_pelo_profissional na sessão."""
    gravacao_obj = get_object_or_404(Gravacoes, id=id)
    if request.method == 'POST':
        gravacao_obj.ia_revisada_pelo_profissional = not gravacao_obj.ia_revisada_pelo_profissional
        gravacao_obj.save()
    return redirect('gravacao', id=id)


@csrf_exempt
def chat_cmae(request, id):
    """Chat RAG com contexto CMAE — usa prompt adaptado ao CMAE."""
    paciente = get_object_or_404(Pacientes, id=id)
    if request.method == 'GET':
        perguntas = Pergunta.objects.filter(
            data_treinamento__recording__paciente=paciente
        ).distinct().order_by('-id')[:20]
        return render(request, 'chat_cmae.html', {
            'paciente': paciente,
            'perguntas': perguntas,
        })
    elif request.method == 'POST':
        pergunta_user = request.POST.get('pergunta')
        pergunta = Pergunta(pergunta=pergunta_user)
        pergunta.save()
        return JsonResponse({'id': pergunta.id})


@csrf_exempt
def stream_response_cmae(request, id):
    """Streaming RAG com prompt adaptado ao CMAE."""
    from prompts.prompts import CMAE_PROMPT
    id_pergunta = request.POST.get('id_pergunta')
    return StreamingHttpResponse(RAGContext().retrieval(id_pergunta, id, prompt_cmae=CMAE_PROMPT))