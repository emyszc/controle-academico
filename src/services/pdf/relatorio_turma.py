
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import (
    colors,
    pagesizes,
)
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import landscape
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle,
)
from reportlab.lib.units import cm
from reportlab.platypus import (
    Flowable,
    LongTable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from src.models import CursoTurma
from .relatorio_base import RelatorioBase


class RelatorioTurma(RelatorioBase):
    _cor_primaria = colors.HexColor('#198754')
    _cor_secundaria = colors.HexColor('#34495E')
    _cor_borda = colors.HexColor('#D5D8DC')
    _cor_fundo = colors.HexColor('#F2F4F4')

    _styles = None

    @classmethod
    def _obter_estilos(cls):
        if cls._styles is None:
            base = getSampleStyleSheet()

            cls._styles = {
                'titulo': ParagraphStyle(
                    'TituloRelatorioTurma',
                    parent=base['Title'],
                    fontName='Helvetica-Bold',
                    fontSize=18,
                    leading=22,
                    textColor=cls._cor_primaria,
                    alignment=TA_CENTER,
                    spaceAfter=4,
                ),
                'subtitulo': ParagraphStyle(
                    'SubtituloRelatorioTurma',
                    parent=base['Normal'],
                    fontSize=9,
                    textColor=colors.grey,
                    alignment=TA_CENTER,
                    spaceAfter=15,
                ),
                'secao': ParagraphStyle(
                    'SecaoRelatorioTurma',
                    parent=base['Heading2'],
                    fontName='Helvetica-Bold',
                    fontSize=11,
                    leading=14,
                    textColor=cls._cor_secundaria,
                    spaceBefore=10,
                    spaceAfter=7,
                ),
                'label': ParagraphStyle(
                    'LabelRelatorioTurma',
                    parent=base['Normal'],
                    fontName='Helvetica-Bold',
                    fontSize=9,
                    textColor=cls._cor_secundaria,
                ),
                'valor': ParagraphStyle(
                    'ValorRelatorioTurma',
                    parent=base['Normal'],
                    fontSize=10,
                ),
                'cabecalho': ParagraphStyle(
                    'CabecalhoRelatorioTurma',
                    parent=base['Normal'],
                    fontName='Helvetica-Bold',
                    fontSize=7,
                    leading=9,
                    textColor=colors.white,
                    alignment=TA_CENTER,
                ),
                'celula': ParagraphStyle(
                    'CelulaRelatorioTurma',
                    parent=base['Normal'],
                    fontSize=7,
                    leading=9,
                ),
                'celula_centralizada': ParagraphStyle(
                    'CelulaCentralizadaRelatorioTurma',
                    parent=base['Normal'],
                    fontSize=7,
                    alignment=TA_CENTER,
                ),
                'legenda': ParagraphStyle(
                    'LegendaRelatorioTurma',
                    parent=base['Normal'],
                    fontSize=8,
                    textColor=colors.grey,
                ),
            }

        return cls._styles

    def __init__(self, curso_turma: CursoTurma):
        self._curso_turma = curso_turma
        self._estilos = self._obter_estilos()

    @staticmethod
    def gerar_pdf(curso_turma: CursoTurma):
        return RelatorioTurma(curso_turma)._gerar()

    def _gerar(self):
        alunos = self._curso_turma.aluno_set.all().order_by('nome')

        dados_alunos = [
            {
                'aluno': aluno,
                'dados': aluno.serializado(
                    incluir_tabela_documentos=True
                ),
            }
            for aluno in alunos
        ]

        tipos_documentos = self._obter_tipos_documentos(
            dados_alunos
        )

        story: list[Flowable] = [
            Paragraph(
                'RELATÓRIO DA TURMA',
                self._estilos['titulo'],
            ),
            Paragraph(
                'Controle Acadêmico — IFPI',
                self._estilos['subtitulo'],
            ),

            self._secao('Identificação da turma', 'turma'),
            self._tabela_identificacao(),

            Spacer(1, 8),

            self._secao('Documentação dos alunos', 'lista'),

            Paragraph(
                'OK = Documento enviado &nbsp;&nbsp; '
                '- = Documento não enviado',
                self._estilos['legenda'],
            ),

            Spacer(1, 6),

            self._tabela_alunos(
                dados_alunos,
                tipos_documentos,
            ),
        ]

        buffer = BytesIO()

        page_size = landscape(pagesizes.A4)

        document = SimpleDocTemplate(
            buffer,
            pagesize=page_size,
            title='Relatório da Turma',
            author='Controle Acadêmico — IFPI',
            **self._margens(page_size),
        )

        document.build(
            story,
            onFirstPage=self._desenhar_pagina,
            onLaterPages=self._desenhar_pagina,
        )

        buffer.seek(0)
        return buffer

    def _obter_tipos_documentos(self, dados_alunos):
        tipos = {}

        for item in dados_alunos:
            for documento in item['dados']['documentos']:
                nome = documento['nome']

                tipos[nome] = (
                    tipos.get(nome, False)
                    or documento['obrigatorio']
                )

        return sorted(
            tipos.items(),
            key=lambda item: item[0].lower(),
        )

    def _tabela_identificacao(self):
        turma = self._curso_turma

        data = [[
            Paragraph('Curso', self._estilos['label']),
            Paragraph(
                escape(turma.curso.nome),
                self._estilos['valor'],
            ),
            Paragraph('Turma', self._estilos['label']),
            Paragraph(
                escape(turma.turma.nome),
                self._estilos['valor'],
            ),
            Paragraph('Ano', self._estilos['label']),
            Paragraph(
                str(turma.ano),
                self._estilos['valor'],
            ),
        ]]

        tabela = Table(
            data,
            colWidths=[
                2 * cm,
                9 * cm,
                2 * cm,
                5 * cm,
                1.5 * cm,
                3 * cm,
            ],
        )

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, 0), self._cor_fundo),
            ('BACKGROUND', (2, 0), (2, 0), self._cor_fundo),
            ('BACKGROUND', (4, 0), (4, 0), self._cor_fundo),
            ('GRID', (0, 0), (-1, -1), 0.4, self._cor_borda),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 9),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
        ]))

        return tabela

    def _tabela_alunos(self, dados_alunos, tipos_documentos):
        largura_util = (
            landscape(pagesizes.A4)[0] - 3 * cm
        )

        largura_nome = 5 * cm
        largura_situacao = 2.5 * cm

        quantidade_documentos = len(tipos_documentos)

        largura_documentos = (
            (largura_util - largura_nome - largura_situacao)
            / quantidade_documentos
            if quantidade_documentos
            else 0
        )

        col_widths = [
            largura_nome,
            largura_situacao,
        ]

        col_widths.extend(
            [largura_documentos] * quantidade_documentos
        )

        data = [[
            Paragraph('Aluno', self._estilos['cabecalho']),
            Paragraph('Situação', self._estilos['cabecalho']),
        ]]

        for nome, _obrigatorio in tipos_documentos:
            titulo = escape(nome)

            data[0].append(
                Paragraph(
                    titulo,
                    self._estilos['cabecalho'],
                )
            )

        estilos_tabela = [
            ('BACKGROUND', (0, 0), (-1, 0), self._cor_primaria),
            ('GRID', (0, 0), (-1, -1), 0.4, self._cor_borda),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
            ('LEFTPADDING', (0, 0), (-1, -1), 4),
            ('RIGHTPADDING', (0, 0), (-1, -1), 4),
            ('TOPPADDING', (0, 0), (-1, -1), 6),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [
                self._cor_fundo,
                colors.white,
            ]),
        ]

        obrigatorios = {
            nome
            for nome, obrigatorio in tipos_documentos
            if obrigatorio
        }

        for indice, item in enumerate(dados_alunos, start=1):
            aluno_dados = item['dados']
            documentos = {
                documento['nome']: documento
                for documento in aluno_dados['documentos']
            }

            enviados = {
                nome
                for nome, documento in documentos.items()
                if documento['enviado']
            }

            pendentes = obrigatorios - enviados

            if not obrigatorios:
                situacao_documental = 'Sem obrigatórios'
            elif pendentes:
                situacao_documental = 'Pendente'
            else:
                situacao_documental = 'Completa'

            linha = [
                Paragraph(
                    escape(aluno_dados['nome']),
                    self._estilos['celula'],
                ),
                Paragraph(
                    situacao_documental,
                    self._estilos['celula_centralizada'],
                ),
            ]

            estilos_tabela.extend([
                (
                    'TEXTCOLOR',
                    (1, indice),
                    (1, indice),
                    colors.red if pendentes else self._cor_primaria,
                ),
            ])

            for coluna, (nome, _) in enumerate(
                tipos_documentos,
                start=2,
            ):
                enviado = nome in enviados

                linha.append(
                    Paragraph(
                        'OK' if enviado else '-',
                        self._estilos['celula_centralizada'],
                    )
                )

                estilos_tabela.append((
                    'TEXTCOLOR',
                    (coluna, indice),
                    (coluna, indice),
                    self._cor_primaria if enviado else colors.grey,
                ))

            data.append(linha)

        if not dados_alunos:
            data.append([
                Paragraph(
                    'Nenhum aluno matriculado nesta turma.',
                    self._estilos['celula'],
                ),
                *([''] * (1 + quantidade_documentos)),
            ])

            estilos_tabela.append((
                'SPAN',
                (0, 1),
                (-1, 1),
            ))

        tabela = LongTable(
            data,
            colWidths=col_widths,
            repeatRows=1,
            splitByRow=1,
        )

        tabela.setStyle(TableStyle(estilos_tabela))

        return tabela
