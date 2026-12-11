from django.shortcuts import render, redirect

from src.models import STATUS_ALUNO, Aluno, Cota, Curso, TipoDocumento, Turma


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

    if ano_ingresso := request.GET.get('ano_ingresso'):
        filtros['ano_ingresso'] = ano_ingresso

    if cota_selecionada := request.GET.get('cota'):
        filtros['cota__id'] = cota_selecionada

    if status_aluno_selecionado := request.GET.get('status'):
        filtros['situacao'] = status_aluno_selecionado

    if modo_matricula := request.GET.get('modo_matricula'):
        if modo_matricula == 'online':
            filtros['matriculado_presencialmente'] = False
        elif modo_matricula == 'presencial':
            filtros['matriculado_presencialmente'] = True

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
        'ano_ingresso': ano_ingresso,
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
        'links': [ { 'url': None, 'label': 'Início' } ],
        'cotas': Cota.objects.order_by('nome'),
        'cota_selecionada': cota_selecionada,
        'status_aluno': STATUS_ALUNO,
        'status_aluno_selecionado': status_aluno_selecionado,
        'modo_matricula': modo_matricula,
    }

    return render(request, 'pendencias/index.html', contexto)
