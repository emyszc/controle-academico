

from datetime import datetime
from io import BytesIO

from reportlab.lib import colors, pagesizes
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import (
    getSampleStyleSheet,
    ParagraphStyle,
)
from reportlab.lib.units import cm
from reportlab.platypus import (
    Flowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from src.models import Aluno
from .relatorio_base import RelatorioBase


class RelatorioAluno(RelatorioBase):
    _cor_primaria = colors.HexColor('#198754')
    _cor_secundaria = colors.HexColor('#34495E')
    _cor_borda = colors.HexColor('#D5D8DC')

    _styles = None

    @classmethod
    def _obter_estilos(cls):
        if cls._styles is None:
            base = getSampleStyleSheet()

            cls._styles = {
                'titulo': ParagraphStyle(
                    'TituloRelatorio',
                    parent=base['Title'],
                    fontName='Helvetica-Bold',
                    fontSize=18,
                    leading=22,
                    textColor=cls._cor_primaria,
                    alignment=TA_CENTER,
                    spaceAfter=4,
                ),
                'subtitulo': ParagraphStyle(
                    'SubtituloRelatorio',
                    parent=base['Normal'],
                    fontSize=9,
                    textColor=colors.grey,
                    alignment=TA_CENTER,
                    spaceAfter=18,
                ),
                'secao': ParagraphStyle(
                    'SecaoRelatorio',
                    parent=base['Heading2'],
                    fontName='Helvetica-Bold',
                    fontSize=12,
                    leading=16,
                    textColor=cls._cor_secundaria,
                    spaceBefore=12,
                    spaceAfter=8,
                ),
                'label': ParagraphStyle(
                    'LabelRelatorio',
                    parent=base['Normal'],
                    fontName='Helvetica-Bold',
                    fontSize=9,
                    textColor=cls._cor_secundaria,
                ),
                'valor': ParagraphStyle(
                    'ValorRelatorio',
                    parent=base['Normal'],
                    fontSize=10,
                    leading=14,
                ),
                'cabecalho_tabela': ParagraphStyle(
                    'CabecalhoTabela',
                    parent=base['Normal'],
                    fontName='Helvetica-Bold',
                    fontSize=9,
                    textColor=colors.white,
                    alignment=TA_CENTER,
                ),
                'celula': ParagraphStyle(
                    'CelulaTabela',
                    parent=base['Normal'],
                    fontSize=8,
                    leading=11,
                ),
                'celula_centralizada': ParagraphStyle(
                    'CelulaCentralizada',
                    parent=base['Normal'],
                    fontSize=8,
                    alignment=TA_CENTER,
                ),
            }

        return cls._styles

    def __init__(self, aluno: Aluno):
        self._aluno = aluno
        self._estilos = self._obter_estilos()

    @staticmethod
    def gerar_pdf(aluno: Aluno):
        return RelatorioAluno(aluno)._gerar()

    def _gerar(self):
        dados = self._aluno.serializado(
            incluir_tabela_documentos=True
        )

        story: list[Flowable] = [
            Paragraph(
                'RELATÓRIO DO ALUNO',
                self._estilos['titulo'],
            ),

            Paragraph(
                'Controle Acadêmico — IFPI',
                self._estilos['subtitulo'],
            ),

            self._secao('Identificação', 'usuario'),
            self._tabela_identificacao(dados),

            self._secao('Resumo documental', 'documento'),
            self._tabela_resumo(dados),

            self._secao('Documentação', 'lista'),
            self._tabela_documentos(dados['documentos']),
        ]

        buffer = BytesIO()

        document = SimpleDocTemplate(
            buffer,
            pagesize=pagesizes.A4,
            title=f"Relatório - {dados['nome']}",
            author='Controle Acadêmico — IFPI',
            **self._margens(pagesizes.A4),
        )

        document.build(
            story,
            onFirstPage=self._desenhar_pagina,
            onLaterPages=self._desenhar_pagina,
        )

        buffer.seek(0)
        return buffer

    def _tabela_identificacao(self, dados):
        campos = [
            [
                ('Nome completo', dados['nome']),
                ('Matrícula', dados['matricula']),
            ],
            [
                ('Curso', dados['curso']),
                ('Turma', dados['turma']),
            ],
            [
                ('Situação Acadêmica', dados['situacao_matricula']),
                ('Situação Documental', dados['situacao'].capitalize() if dados['situacao'] != 'apto' else 'Regular'),
            ],
            [
                (
                    'Biblioteca',
                    'Regular' if dados['biblioteca'] else 'Irregular',
                ),
                (
                    'Disciplina',
                    'Regular' if dados['disciplina'] else 'Irregular',
                ),
            ],
        ]

        data = []

        for linha in campos:
            celulas = []

            for label, valor in linha:
                celulas.extend([
                    Paragraph(label, self._estilos['label']),
                    Paragraph(str(valor), self._estilos['valor']),
                ])

            data.append(celulas)

        tabela = Table(
            data,
            colWidths=[2.5 * cm, 6 * cm, 2.5 * cm, 6 * cm],
        )

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F2F4F4')),
            ('BACKGROUND', (2, 0), (2, -1), colors.HexColor('#F2F4F4')),
            ('GRID', (0, 0), (-1, -1), 0.4, self._cor_borda),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ]))

        return tabela


    def _tabela_resumo(self, dados):
        docs_total = dados['docs_total']
        docs_enviados = dados['docs']
        obrigatorios = dados['docs_obrigatorios_enviados']

        data = [
            [
                Paragraph('Documentos Relacionados', self._estilos['label']),
                Paragraph('Documentos Enviados', self._estilos['label']),
                Paragraph('Documentos Obrigatórios Enviados', self._estilos['label']),
            ],
            [
                str(docs_total),
                str(docs_enviados),
                str(obrigatorios),
            ],
        ]

        tabela = Table(
            data,
            colWidths=[17 / 3 * cm] * 3,
        )

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#F2F4F4')),
            ('TEXTCOLOR', (0, 1), (-1, 1), self._cor_primaria),
            ('FONTNAME', (0, 1), (-1, 1), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 1), (-1, 1), 18),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('BOX', (0, 0), (-1, -1), 0.5, self._cor_borda),
            ('INNERGRID', (0, 0), (-1, -1), 0.4, self._cor_borda),
            # ('TOPPADDING', (0, 0), (-1, -1), 10),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ]))

        return tabela

    def _tabela_documentos(self, documentos):
        data = [[
            Paragraph('Documento', self._estilos['cabecalho_tabela']),
            Paragraph('Obrigatório', self._estilos['cabecalho_tabela']),
            Paragraph('Enviado', self._estilos['cabecalho_tabela']),
        ]]

        for documento in documentos:
            obrigatoriedade_documento = {
                True: 'Sim',
                False: 'Não'
            }

            data.append([
                Paragraph(
                    str(documento['nome']),
                    self._estilos['celula'],
                ),
                Paragraph(
                    obrigatoriedade_documento.get(documento['obrigatorio'], 'Não se Aplica'),
                    self._estilos['celula_centralizada'],
                ),
                Paragraph(
                    'Sim' if documento['enviado'] else 'Não',
                    self._estilos['celula_centralizada'],
                ),
            ])

        if not documentos:
            data.append([
                Paragraph(
                    'Nenhum documento cadastrado.',
                    self._estilos['celula'],
                ),
                '',
                '',
            ])

        tabela = Table(
            data,
            colWidths=[9 * cm, 4 * cm, 4 * cm],
            repeatRows=1,
        )

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), self._cor_primaria),
            ('GRID', (0, 0), (-1, -1), 0.4, self._cor_borda),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [
                colors.HexColor('#F2F4F4'),
                colors.white,
            ]),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
            ('LEFTPADDING', (0, 0), (-1, -1), 8),
            ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
        ]))

        return tabela
