from django.shortcuts import render, redirect

from src.models import Aluno, Curso, TipoDocumento, Turma


def index(request):
    if not request.user.is_authenticated:
        return redirect('login')

    filtros = {}
    ano_selecionado = None
    turma_selecionada = None
    if turma_ano := request.GET.get('turma_ano'):
        if '_' in turma_ano:
            turma_selecionada, ano_selecionado = turma_ano.split('_', 1)

            filtros['curso_turma__ano'] = ano_selecionado
            filtros['curso_turma__turma__nome'] = turma_selecionada

    if id_curso_selecionado := request.GET.get('curso', ''):
        id_curso_selecionado = int(id_curso_selecionado)
        filtros['curso_turma__curso__pk'] = id_curso_selecionado

    if id_turma_selecionada := request.GET.get('turma', ''):
        filtros['curso_turma__turma__pk'] = id_turma_selecionada

    docs_total = TipoDocumento.objects.count()

    alunos = [
        aluno.serializado(docs_total)
        for aluno in Aluno.objects.filter(**filtros).exclude(curso_turma=None)
    ]
    
    if situacao := request.GET.get('situacao', ''):
        alunos = list(filter(lambda aluno: aluno['situacao'] == situacao, alunos))

    if busca := request.GET.get('busca', '').strip():
        alunos = list(filter(lambda aluno: busca.lower() in aluno['resumo_dados'], alunos))

    resumo = {}
    for s in ('completo', 'apto', 'pendente'):
        resumo[s] = sum(1 for a in alunos if a['situacao'] == s)

    cursos = Curso.objects.order_by('nome').all()
    alunos_por_curso = {}

    grupos = {}
    for aluno in alunos:
        chave = f'{aluno["curso_id"]}_{aluno["curso_turma_id"]}'

        grupos.setdefault(chave, [])
        alunos_por_curso.setdefault(int(aluno['curso_id']), 0)

        grupos[chave].append(aluno)
        alunos_por_curso[int(aluno['curso_id'])] += 1

    opcoes_situacao = []
    for v, n in (('completo', 'Completo'), ('apto', 'Apto'), ('pendente', 'Pendente')):
        opcoes_situacao.append({'valor': v, 'nome': n, 'sel': v == situacao})


    contexto = {
        'alunos_por_curso': alunos_por_curso,
        'grupos': grupos,
        'resumo': resumo,
        'total_exibidos': len(alunos),
        'opcoes_situacao': opcoes_situacao,
        'busca': busca,
        'cursos': cursos,
        'turmas': Turma.objects.all(),
        'anos': ['1', '2', '3'],
        'id_curso_selecionado': id_curso_selecionado,
        'ano_selecionado': ano_selecionado,
        'turma_selecionada': turma_selecionada,
        'docs_total': docs_total,
        'links': [ { 'url': None, 'label': 'Início' } ]
    }

    return render(request, 'pendencias/index.html', contexto)
