
from django.urls import reverse
import papertrail

from django.shortcuts import render, redirect
from django.contrib import messages
from src.models import Aluno, Cota, Curso, Turma, SEXOS
from src.forms import CursoTurmaForm
from src.views import render_form_errors


def contexto_basico_curso(codigo_curso=None, curso=None, cotas=None):
    contexto = {
        'anos': [1, 2, 3],
        'sexos': SEXOS
    }

    if cotas:
        contexto['cotas'] = cotas
    else:
        contexto['cotas'] = Cota.objects.order_by('nome')

    if not curso:
        curso = Curso.objects.filter(codigo=codigo_curso).first()

    if curso:
        contexto['curso'] = curso
        contexto['cursos_turmas_por_ano'] = {}
        contexto['turmas_totais'] = 0

        for ano in contexto['anos']:
            contexto['cursos_turmas_por_ano'][ano] = curso.cursoturma_set.filter(ano=ano).order_by('turma__nome')
            contexto['turmas_totais'] += contexto['cursos_turmas_por_ano'][ano].count()

            for curso_turma in contexto['cursos_turmas_por_ano'][ano]:
                curso_turma.alunos = Aluno.objects.filter(curso_turma=curso_turma).order_by('nome')
                curso_turma.total_alunos = curso_turma.alunos.count()

        contexto['links'] = [
            { 'url': reverse('index'), 'label': 'Início' },
            { 'url': reverse('cursos'), 'label': 'Cursos' },
            { 'url': None, 'label': curso.nome },
        ]

    return contexto


def cursos(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        turma_id = request.POST.get('turma')
        curso_id = request.POST.get('curso')
        ano = request.POST.get('ano')

        form = CursoTurmaForm({
            'turma': turma_id,
            'curso': curso_id,
            'ano': ano
        })

        if form.is_valid():
            messages.success(request, 'Cadastro realizado com sucesso!')
            form.save()

            papertrail.log(
                'turma-criada',
                f'Turma {form.instance.turma.nome} do {ano}º ano do Curso {form.instance.curso.nome} criada!',
                targets={ 'user': request.user, 'curso_turma': form.instance },
            )
        else:
            render_form_errors(request, form)

    contexto = {
        'anos': [1, 2, 3],
        'cursos': Curso.objects.all(),
        'turmas': Turma.objects.all(),
        'quantidade_turmas_por_curso': {},
        'quantidade_alunos_por_curso': {},
        'eventos': papertrail.filter(
            type__in=[
                'aluno-criado', 'aluno-editado', 'aluno-deletado',
                'turma-criada', 'documento-alterado', 'documento-anexado',
            ]
        ).order_by('-timestamp')[:10],
        'links': [
            { 'url': reverse('index'), 'label': 'Início' },
            { 'url': None, 'label': 'Cursos' }
        ]
    }

    for curso in contexto['cursos']:
        contexto['quantidade_turmas_por_curso'][curso.codigo] = curso.curso_turmas().count()
        contexto['quantidade_alunos_por_curso'][curso.codigo] = curso.alunos().count()

    return render (request, 'cursos/cursos.html', contexto)

def curso(request, codigo):
    if not request.user.is_authenticated:
        return redirect('login')

    contexto = contexto_basico_curso(codigo)

    if contexto.get('curso'):
        return render(request, 'cursos/curso.html', contexto)

    return redirect('not_found')

def login(request):
    print(f'Dados recebidos: {request.GET}')
    return render (request, 'cursos/cursos.html')
