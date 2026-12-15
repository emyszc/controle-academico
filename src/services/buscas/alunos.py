
from typing import Any, TypedDict

from django.db.models import QuerySet

from src.models import STATUS_ALUNO, Aluno, Cota, Curso, Turma


class Busca(TypedDict, total=False):
    ano_ingresso: str
    ano_formacao: int
    ano_selecionado: str
    busca: str
    cota_selecionada: str
    id_curso_selecionado: int
    id_turma_selecionada: int
    modo_matricula: str
    situacao: str
    status_aluno_selecionado: str
    turma_selecionada: str


class Situacao(TypedDict):
    nome: str
    sel: bool
    valor: str


class OpcoesBusca(TypedDict):
    anos: list[str]
    cotas: QuerySet[Cota]
    cursos: QuerySet[Curso]
    situacoes: list[Situacao]
    status_aluno: list[str]
    turmas: QuerySet[Turma]


def gerar_opcoes_busca(busca: Busca, opcoes_busca_iniciais: OpcoesBusca | None = None) -> OpcoesBusca:
    opcoes_situacao = []
    for v, n in (('completo', 'Completo'), ('apto', 'Apto'), ('pendente', 'Pendente')):
        opcoes_situacao.append({'valor': v, 'nome': n, 'sel': v == busca.get('situacao')})

    if opcoes_busca_iniciais:
        cotas = opcoes_busca_iniciais['cotas']
        cursos = opcoes_busca_iniciais['cursos']
        turmas = opcoes_busca_iniciais['turmas']
    else:
        cotas = Cota.objects.order_by('nome')
        cursos = Curso.objects.order_by('nome')
        turmas = Turma.objects.order_by('nome')

    return {
        'anos': ['1', '2', '3'],
        'cotas': cotas,
        'cursos': cursos,
        'situacoes': opcoes_situacao,
        'status_aluno': STATUS_ALUNO,
        'turmas': turmas,
    }


class BuscaAlunos:
    @staticmethod
    def buscar(
        dados_buscados: dict[str, Any],
        alunos: QuerySet[Aluno] = Aluno.objects.all(),
        filtros_excluintes: dict[str, Any] = {}
    ) -> tuple[list[Aluno], Busca, OpcoesBusca]:
        busca: Busca = {}
        filtros = {}

        if turma_ano := dados_buscados.get('turma_ano'):
            if '_' in turma_ano:
                turma_selecionada, ano_selecionado = turma_ano.split('_', 1)

                busca['turma_selecionada'] = turma_selecionada
                busca['ano_selecionado'] = ano_selecionado

                alunos = alunos.filter(
                    curso_turma__ano=ano_selecionado,
                    curso_turma__turma__nome=turma_selecionada,
                ) | alunos.filter(
                    ultimo_curso_turma__ano=ano_selecionado,
                    ultimo_curso_turma__turma__nome=turma_selecionada,
                )

        if id_curso_selecionado := dados_buscados.get('curso', ''):
            id_curso_selecionado = int(id_curso_selecionado)
            busca['id_curso_selecionado'] = id_curso_selecionado

            alunos = alunos.filter(
                curso_turma__curso__pk=id_curso_selecionado
            ) | alunos.filter(
                ultimo_curso_turma__curso__pk=id_curso_selecionado
            )

        if id_turma_selecionada := dados_buscados.get('turma', ''):
            busca['id_turma_selecionada'] = id_turma_selecionada

            alunos = alunos.filter(
                curso_turma__turma__pk=id_turma_selecionada
            ) | alunos.filter(
                ultimo_curso_turma__turma__pk=id_turma_selecionada
            )

        if ano_formacao := dados_buscados.get('ano_formacao'):
            filtros['ano_formacao'] = ano_formacao
            filtros['curso_turma'] = None
            busca['ano_formacao'] = ano_formacao

        if ano_ingresso := dados_buscados.get('ano_ingresso'):
            filtros['ano_ingresso'] = ano_ingresso
            busca['ano_ingresso'] = ano_ingresso

        if cota_selecionada := dados_buscados.get('cota'):
            filtros['cota__id'] = cota_selecionada
            busca['cota_selecionada'] = cota_selecionada

        if status_aluno_selecionado := dados_buscados.get('status'):
            filtros['situacao'] = status_aluno_selecionado
            busca['status_aluno_selecionado'] = status_aluno_selecionado

        if modo_matricula := dados_buscados.get('modo_matricula'):
            busca['modo_matricula'] = modo_matricula

            if modo_matricula == 'online':
                filtros['matriculado_presencialmente'] = False
            elif modo_matricula == 'presencial':
                filtros['matriculado_presencialmente'] = True

        alunos = alunos.filter(**filtros).exclude(**filtros_excluintes)

        alunos_serializados = [ aluno.serializar() for aluno in alunos ]

        if situacao := dados_buscados.get('situacao'):
            alunos_serializados = filter(lambda aluno: aluno.serializado().get('situacao') == situacao, alunos_serializados)
            busca['situacao'] = situacao

        if q := dados_buscados.get('busca', '').strip():
            alunos_serializados = filter(lambda aluno: q.lower() in aluno.serializado().get('resumo_dados'), alunos_serializados)
            busca['busca'] = q

        alunos_serializados = list(alunos_serializados)

        return alunos_serializados, busca, gerar_opcoes_busca(busca)

