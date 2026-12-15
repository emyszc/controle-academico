
from django.db.models.functions import Coalesce
import papertrail

from django.core.paginator import Paginator
from django.urls import reverse

from django.contrib import messages
from django.http import FileResponse, HttpResponseNotAllowed
from django.shortcuts import render, redirect

from src.forms import AlunoForm, DocumentoForm
from src.forms.aluno import DadosAcademicosForm
from src.models import SEXOS, STATUS_ALUNO, Aluno, Cota, Curso, Documento, TipoDocumento
from src.views import render_form_errors
from src.views.cursos import contexto_basico_curso
from src.services import BuscaAlunos, RelatorioAluno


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

        src = request.GET.get('src')

        links = [ { 'label': 'Início', 'url': reverse('index') } ]

        if src == 'cursos':
            links.extend([
                { 'label': 'Cursos', 'url': reverse('cursos') },
                { 'label': aluno.ct.curso.nome, 'url': reverse('curso', args=[aluno.ct.curso.codigo]) },
            ])
        else:
            links.extend([
                { 'label': 'Alunos', 'url': reverse('alunos') },
            ])

        links.append({ 'label': aluno.nome, 'url': None })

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
            'links': links
        })

    return redirect('not_found')


def index(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        return cadastrar_aluno(request)

    if request.method == 'GET':
        return listagem_alunos(request)

    return HttpResponseNotAllowed(['GET', 'POST'])


def listagem_alunos(request):
    alunos = Aluno.objects.annotate(
        curso=Coalesce('curso_turma__curso__nome', 'ultimo_curso_turma__curso__nome'),
        turma=Coalesce('curso_turma__turma__nome', 'ultimo_curso_turma__turma__nome'),
        ano=Coalesce('curso_turma__ano', 'ultimo_curso_turma__ano'),
    ).order_by('curso', '-ano', 'turma', 'nome')

    alunos, busca, opcoes_busca = BuscaAlunos.buscar(request.GET, alunos)

    paginator = Paginator(alunos, request.GET.get('per_page', 10))
    page = paginator.page(request.GET.get('page', 1))

    return render(request, 'alunos/listagem.html', {
        'page': page,
        'busca': busca,
        'opcoes_busca': opcoes_busca,
        'links': [
            { 'url': reverse('index'), 'label': 'Início' },
            { 'url': None, 'label': 'Alunos' },
        ]
    })


def cadastrar_aluno(request):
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

        return redirect(reverse('aluno', args=[aluno.matricula], query={'src': request.GET.get('src', '')}))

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

            return redirect(f'/alunos/{aluno.matricula}/?{request.GET.urlencode()}')

        return redirect('not_found')

    return HttpResponseNotAllowed(['POST'])

def relatorio(request, matricula):
    if not request.user.is_authenticated:
        return redirect('login')

    if aluno := Aluno.objects.filter(matricula=matricula).first():
        buffer = RelatorioAluno.gerar_pdf(aluno)

        return FileResponse(buffer, filename=f'{aluno.matricula}.pdf')

    return redirect('not_found')
