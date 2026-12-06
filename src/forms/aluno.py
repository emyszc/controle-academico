
from django import forms
from django.utils import timezone

from src.models import Aluno, TipoDocumento


class AlunoForm(forms.ModelForm):
    situacao = forms.CharField(required=False)

    class Meta:
        model = Aluno
        fields = (
            'nome', 'email', 'matricula', 'data_nascimento',
            'curso_turma', 'situacao', 'matriculado_presencialmente',
            'ano_ingresso'
        )

    def clean(self):
        data = super().clean()

        if self.instance.pk:
            curso_turma = data.pop('curso_turma')
            data.setdefault('curso_turma', curso_turma or self.instance.curso_turma)
        else:
            data.setdefault('situacao', 'R')

        return data

    def clean_ano_ingresso(self):
        if ano_ingresso := self.cleaned_data.get('ano_ingresso'):
            agora = timezone.now()

            if ano_ingresso <= 0:
                self.add_error('ano_ingresso', 'É necessário ser um valor positivo')
            elif ano_ingresso > agora.year:
                self.add_error('ano_ingresso', 'É necessário ser anterior, ou igual, ao ano atual')

        return ano_ingresso

class DadosAcademicosForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ('situacao', 'curso_turma')

    def clean(self):
        data = super().clean()

        data.setdefault('curso_turma', self.instance.curso_turma)

        return data

    def clean_situacao(self):
        situacao = self.cleaned_data.get('situacao')

        if situacao == 'F':
            documentos_aluno = self.instance.documento_set.filter(tipo__obrigatorio=True).count()
            documentos_obrigatorios = TipoDocumento.objects.filter(obrigatorio=True).count()
            documentos_faltando = documentos_obrigatorios - documentos_aluno

            if documentos_faltando:
                self.add_error(
                    'situacao',
                    f'Aluno ainda não está apto para formar! Há {documentos_faltando} documentos faltando!'
                )

        return situacao

