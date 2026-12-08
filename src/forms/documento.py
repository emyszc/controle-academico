
from django import forms

from src.models import Documento


class DocumentoForm(forms.ModelForm):
    class Meta:
        model = Documento
        fields = ('informacao', 'arquivo', 'tipo')

    def clean(self):
        data = super().clean()

        if tipo_documento := data.get('tipo'):
            if not data.get('arquivo'):
                if tipo_documento.arquivo_obrigatorio:
                    self.add_error('arquivo', f'Necessário anexar um arquivo para este tipo de documento [{tipo_documento.nome}]')
                elif not (data.get('informacao') or '').strip():
                    self.add_error('informacao', f'Necessário adicionar informação/arquivo para este tipo de documento [{tipo_documento.nome}]')

        return data

