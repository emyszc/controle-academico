from django.shortcuts import render, redirect

from src.models import STATUS_ALUNO, Cota
from src.services import BuscaAlunos


def index(request):
    if not request.user.is_authenticated:
        return redirect('login')

    alunos, busca, opcoes_busca = BuscaAlunos.buscar(request.GET, filtros_excluintes={'curso_turma': None})

    resumo = {}
    for s in ('completo', 'apto', 'pendente'):
        resumo[s] = sum(1 for a in alunos if a.serializado()['situacao'] == s)

    alunos_por_curso = {}

    grupos = {}
    for aluno in alunos:
        chave = f'{aluno.serializado()["curso_id"]}_{aluno.serializado()["curso_turma_id"]}'

        grupos.setdefault(chave, [])
        alunos_por_curso.setdefault(int(aluno.serializado()['curso_id']), 0)

        grupos[chave].append(aluno)
        alunos_por_curso[int(aluno.serializado()['curso_id'])] += 1

    contexto = {
        'alunos_por_curso': alunos_por_curso,
        'grupos': grupos,
        'resumo': resumo,
        'total_exibidos': len(alunos),
        'busca': busca,
        'anos': ['1', '2', '3'],
        'links': [ { 'url': None, 'label': 'Início' } ],
        'cotas': Cota.objects.order_by('nome'),
        'status_aluno': STATUS_ALUNO,
        'busca': busca,
        'opcoes_busca': opcoes_busca,
    }

    return render(request, 'pendencias/index.html', contexto)
