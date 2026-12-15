
from django.utils import timezone

from pathlib import Path

from reportlab.lib import colors, units
from reportlab.platypus import Flowable


class TituloSecao(Flowable):
    COR_VERDE = colors.HexColor('#198754')
    COR_AZUL = colors.HexColor('#20364A')

    def __init__(self, titulo, icone):
        super().__init__()
        self.titulo = titulo
        self.icone = icone
        self.height = 33

    def wrap(self, aW, aH):
        self.width = aW
        return self.width, self.height

    def draw(self):
        c = self.canv

        c.setFillColor(self.COR_VERDE)
        c.roundRect(0, 2, 3, 18, 1, fill=1, stroke=0)

        self._desenhar_icone(c, 13, 5)

        c.setFillColor(self.COR_AZUL)
        c.setFont('Helvetica-Bold', 12)
        c.drawString(34, 7, self.titulo)

    def _desenhar_icone(self, c, x, y):
        c.saveState()

        c.setStrokeColor(self.COR_AZUL)
        c.setFillColor(self.COR_AZUL)
        c.setLineWidth(1.5)

        if self.icone == 'usuario':
            c.circle(x + 7, y + 11, 3, fill=1, stroke=0)
            c.roundRect(x + 2, y, 10, 7, 3, fill=1, stroke=0)
        elif self.icone == 'turma':
            c.circle(x + 4, y + 12, 2.5, fill=1, stroke=0)
            c.circle(x + 11, y + 12, 2.5, fill=1, stroke=0)
            c.roundRect(x, y + 1, 7, 7, 2, fill=1, stroke=0)
            c.roundRect(x + 7, y + 1, 7, 7, 2, fill=1, stroke=0)
        elif self.icone == 'documento':
            c.roundRect(x + 2, y, 11, 15, 1, fill=0, stroke=1)

            for i in range(3):
                c.line(x + 4, y + 10 - i * 4, x + 11, y + 10 - i * 4)
        elif self.icone == 'lista':
            for i in range(3):
                pos_y = y + 12 - i * 5

                c.circle(x + 2, pos_y, 1, fill=1, stroke=0)
                c.line(x + 5, pos_y, x + 14, pos_y)

        c.restoreState()


class RelatorioBase:
    COR_VERDE = colors.HexColor('#198754')
    COR_AZUL = colors.HexColor('#20364A')

    _assets = Path(__file__).resolve().parent / 'assets'

    _header = _assets / 'ifpi_relatorio_header.png'
    _footer = _assets / 'ifpi_relatorio_footer.png'

    @staticmethod
    def _secao(titulo, icone):
        return TituloSecao(titulo, icone)

    @classmethod
    def _margens(cls, page_size):
        largura, _ = page_size

        header_width = largura - 2.4 * units.cm
        header_height = header_width * 95 / 1055

        footer_height = largura * 56 / 1055

        return {
            'leftMargin': 1.2 * units.cm,
            'rightMargin': 1.2 * units.cm,
            'topMargin': header_height + 1.1 * units.cm,
            'bottomMargin': footer_height + 1.0 * units.cm,
        }

    @classmethod
    def _desenhar_pagina(cls, canvas, document):
        canvas.saveState()

        largura, altura = canvas._pagesize

        header_width = largura - 2.4 * units.cm
        header_height = header_width * 140 / 1055 - 10

        canvas.drawImage(
            str(cls._header),
            1.2 * units.cm,
            altura - header_height - 0.4 * units.cm,
            width=header_width,
            height=header_height,
            preserveAspectRatio=True,
            mask='auto',
        )

        footer_height = largura * 56 / 1055

        canvas.drawImage(
            str(cls._footer),
            0,
            0,
            width=largura,
            height=footer_height,
            preserveAspectRatio=True,
            mask='auto',
        )

        canvas.setFont('Helvetica', 8)
        canvas.setFillColor(cls.COR_AZUL)

        canvas.drawString(
            1.2 * units.cm,
            footer_height + 0.35 * units.cm,
            f"Emitido em: {timezone.localtime().strftime('%d/%m/%Y %H:%M')}",
        )

        canvas.drawRightString(
            largura - 1.2 * units.cm,
            footer_height + 0.35 * units.cm,
            f'Página {document.page}',
        )

        canvas.restoreState()
