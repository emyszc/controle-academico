
from django.urls import reverse
import papertrail

from django.contrib import messages
from django.http import FileResponse, HttpResponseNotAllowed
from django.shortcuts import render, redirect

from src.forms import AlunoForm, DocumentoForm
from src.forms.aluno import DadosAcademicosForm
from src.models import SEXOS, STATUS_ALUNO, Aluno, Cota, Curso, Documento, TipoDocumento
from src.views import render_form_errors
from src.views.cursos import contexto_basico_curso
from src.services import RelatorioAluno


def aluno_documentos(matricula=None, aluno=None, dados_aluno=None):
    documentos = []

    if not aluno:
        aluno = Aluno.objects.filter(matricula=matricula).first()

    if aluno:
        documentos = []

        for tipo_documento in TipoDocumento.objects.all():
            if documento := aluno.documento_set.filter(tipo=tipo_documento).first():
                documentos.append(DocumentoForm(instance=documento))
            else:
                documento = Documento(tipo=tipo_documento)
                documentos.append(DocumentoForm(instance=documento))

    form_dados_basicos = AlunoForm(dados_aluno, instance=aluno)
    form_dados_academicos = DadosAcademicosForm(dados_aluno, instance=aluno)

    return aluno, documentos, form_dados_basicos, form_dados_academicos

def aluno(request, matricula):
    if not request.user.is_authenticated:
        return redirect('login')

    aluno, documentos, dados_basicos_form, dados_academicos_form = aluno_documentos(matricula, dados_aluno=request.POST)

    if aluno:
        if request.method == 'POST':
            if dados_basicos_form.is_valid():
                dados_basicos_form.save()
                messages.success(request, 'Dados alterados com sucesso!')

                evento = 'aluno-editado'
                mensagem = f'Aluno {aluno.nome} editado!'

                papertrail.log(evento, mensagem, targets={
                    'user': request.user,
                    'aluno': aluno,
                }, data=dados_basicos_form.cleaned_data)
            else:
                render_form_errors(request, dados_basicos_form)

        cotas = Cota.objects.order_by('nome')
        cursos = Curso.objects.order_by('nome')
        dados_cursos = list(map(lambda curso: contexto_basico_curso(curso=curso, cotas=cotas), cursos))

        alteracoes = papertrail.related_to(aluno=aluno)

        return render(request, 'alunos/aluno.html', {
            'aluno': aluno,
            'cotas': cotas,
            'sexos': SEXOS,
            'documentos': documentos,
            'dados_basicos_form': dados_basicos_form,
            'dados_academicos_form': dados_academicos_form,
            'dados_cursos': dados_cursos,
            'cursos': cursos,
            'anos': [1, 2, 3],
            'situacoes': STATUS_ALUNO,
            'alteracoes': alteracoes,
            'links': [
                { 'label': 'Início', 'url': reverse('index') },
                { 'label': 'Cursos', 'url': reverse('cursos') },
                { 'label': aluno.curso_turma.curso.nome, 'url': reverse('curso', args=[aluno.curso_turma.curso.codigo]) },
                { 'label': aluno.nome, 'url': None },
            ]
        })

    return redirect('not_found')


def cadastrar_aluno(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = AlunoForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, 'Aluno cadastrado com sucesso!')

            nome_aluno = form.instance.nome
            papertrail.log('aluno-criado', f'Aluno {nome_aluno} criado!', targets={
                'user': request.user,
                'aluno': form.instance,
            }, data=form.cleaned_data)
        else:
            render_form_errors(request, form)

        contexto = contexto_basico_curso(request.POST.get('codigo_curso'))
        contexto['form'] = form

        return render(request, 'cursos/curso.html', contexto)

    return redirect('not_found')


def enviar_documento(request, matricula):
    if not request.user.is_authenticated:
        return redirect('login')

    if aluno := Aluno.objects.filter(matricula=matricula).first():
        tipo_documento_id = request.POST.get('tipo')

        if documento := Documento.objects.filter(aluno=aluno, tipo__pk=tipo_documento_id).first():
            form = DocumentoForm(request.POST, request.FILES, instance=documento)
        else:
            form = DocumentoForm(request.POST, request.FILES)

        if form.is_valid():
            form.instance.aluno = aluno

            if form.instance.pk:
                evento = 'documento-alterado'
                mensagem = f'Documento {form.instance.tipo.nome} para o aluno {aluno.nome} alterado!'
            else:
                evento = 'documento-anexado'
                mensagem = f'Documento {form.instance.tipo.nome} para o aluno {aluno.nome} anexado!'

            form.save()

            messages.success(request, mensagem)

            papertrail.log(
                evento,
                mensagem,
                targets={ 'user': request.user, 'aluno': aluno },
                data=form.cleaned_data,
            )
        else:
            render_form_errors(request, form)

        return redirect(reverse('aluno', args=[aluno.matricula]))

    return redirect('not_found')


def deletar(request, matricula):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        if aluno := Aluno.objects.filter(matricula=matricula).first():
            curso_turma = aluno.curso_turma
            curso = curso_turma.curso
            turma = curso_turma.turma
            ano = curso_turma.ano

            mensagem = f'Aluno {aluno.nome} com matrícula {aluno.matricula}, do curso {curso.nome}, {ano}º Ano e Turma {turma.nome} deletado!'

            aluno.delete()

            messages.success(request, 'Aluno deletado com sucesso!')

            papertrail.log(
                'aluno-deletado',
                mensagem,
                targets={ 'user': request.user },
            )

            return redirect(f'/cursos/{curso.codigo}/')

        return redirect('not_found')

    return HttpResponseNotAllowed(['POST'])


def atualizar_dados_academicos(request, matricula):
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')

        if aluno := Aluno.objects.filter(matricula=matricula).first():
            form = DadosAcademicosForm(request.POST, instance=aluno)

            if form.is_valid():
                form.save()

                messages.success(request, 'Dados Acadêmicos Alterados com sucesso!')

                papertrail.log(
                    'aluno-editado',
                    f'Aluno {aluno.nome} editado!',
                    targets={ 'user': request.user, 'aluno': aluno },
                    data=form.cleaned_data,
                )
            else:
                render_form_errors(request, form)

            return redirect(f'/alunos/{aluno.matricula}/')

        return redirect('not_found')

    return HttpResponseNotAllowed(['POST'])

def relatorio(request, matricula):
    if not request.user.is_authenticated:
        return redirect('login')

    if aluno := Aluno.objects.filter(matricula=matricula).first():
        buffer = RelatorioAluno.gerar_pdf(aluno)

        return FileResponse(buffer, filename=f'{aluno.matricula}.pdf')

    return redirect('not_found')
