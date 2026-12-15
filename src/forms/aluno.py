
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
            'ano_ingresso', 'cota', 'sexo'
        )

    def clean(self):
        data = super().clean()

        if self.instance.pk:
            curso_turma = data.pop('curso_turma')
            data.setdefault('curso_turma', curso_turma or self.instance.curso_turma)
        else:
            data.setdefault('situacao', 'R')

        return data

    def clean_curso_turma(self):
        curso_turma = self.cleaned_data.get('curso_turma')

        if curso_turma is None and self.instance.pk is None:
            raise forms.ValidationError('É necessário vincular o aluno a uma turma')

        return curso_turma

    def clean_ano_ingresso(self):
        if ano_ingresso := self.cleaned_data.get('ano_ingresso'):
            erro = None
            agora = timezone.now()

            if ano_ingresso <= 0:
                erro = 'É necessário ser um valor positivo'
            elif ano_ingresso > agora.year:
                erro = 'É necessário ser anterior, ou igual, ao ano atual'

            if erro:
                raise forms.ValidationError(erro)

        return ano_ingresso

class DadosAcademicosForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ('curso_turma', 'ultimo_curso_turma', 'situacao', 'ano_formacao')

    def clean_ano_formacao(self):
        ano_formacao = self.cleaned_data.get('ano_formacao')
        situacao = self.cleaned_data.get('situacao')

        if situacao == 'F':
            if not ano_formacao:
                raise forms.ValidationError('Este campo é obrigatório!')

            if ano_formacao > timezone.now().year:
                raise forms.ValidationError('É necessário ser igual ou inferior ao ano atual!')

            if ano_formacao <= 0:
                raise forms.ValidationError('É necessário ser um valor positivo!')

            if ano_formacao < self.instance.ano_ingresso:
                raise forms.ValidationError(f'É necessário ser superior ao Ano de Ingresso: {self.instance.ano_ingresso}!')

            return ano_formacao

    def clean(self):
        data = super().clean()

        situacao = data.get('situacao')

        if situacao == 'R':
            if not data.get('curso_turma'):
                self.add_error('situacao', 'É necessário vincular o aluno a uma turma')
                self.add_error('curso_turma', 'Este campo é obrigatório')
            else:
                data['ultimo_curso_turma'] = None
                data['ano_formacao'] = None
        elif situacao == 'F':
            if self.instance.situacao in 'RF':
                documentos_aluno = self.instance.documento_set.filter(tipo__obrigatorio=True).count()
                documentos_obrigatorios = TipoDocumento.objects.filter(obrigatorio=True).count()
                documentos_faltando = documentos_obrigatorios - documentos_aluno

                erros = []

                mensagem_basica = 'Aluno ainda não está apto para formar!'

                if self.instance.idade() >= 18:
                    if not self.instance.documento_set.filter(tipo__codigo='quitacao_eleitoral').exists():
                        documentos_faltando += 1

                        erros.append(f'{mensagem_basica} Quitação Eleitoral não anexada!')

                    if not self.instance.documento_set.filter(tipo__codigo='titulo_eleitoral').exists():
                        documentos_faltando += 1

                        erros.append(f'{mensagem_basica} Título Eleitoral não anexado/informado!')

                    if self.instance.sexo == 'M':
                        if not self.instance.documento_set.filter(tipo__codigo='quitacao_militar').exists():
                            documentos_faltando += 1

                            erros.append(f'{mensagem_basica} Quitação Militar não anexada!')

                if codigo_cota := self.instance.cota and self.instance.cota.codigo:
                    if (
                        codigo_cota == 'baixa_renda'
                        and not self.instance.documento_set.filter(tipo__codigo='renda').exists()
                    ):
                        documentos_faltando += 1

                        erros.append(f'{mensagem_basica} Comprovante de Renda não anexado!')

                    if (
                        codigo_cota == 'pcd'
                        and not self.instance.documento_set.filter(tipo__codigo='laudo_medico').exists()
                    ):
                        documentos_faltando += 1

                        erros.append(f'{mensagem_basica} Laudo Médico não anexado!')

                for tipo_documento in TipoDocumento.objects.filter(
                    obrigatorio=True
                ).exclude(id__in=self.instance.documento_set.values_list('tipo__id', flat=True)):
                    erros.append(f'{mensagem_basica} {tipo_documento.nome} não anexado!')

                if documentos_faltando:
                    erros.append(f'{mensagem_basica} Há {documentos_faltando} documentos faltando!')

                if self.instance.ct.ano != 3:
                    erros.append(f'{mensagem_basica} Necessário estar no terceiro ano!')
            else:
                erros = ['Aluno não está apto! É necessário estar Regularmente Matriculado']

            if erros:
                for erro in erros[::-1]:
                    self.add_error('situacao', erro)
            else:
                data['ultimo_curso_turma'] = self.instance.ct
                data['curso_turma'] = None
        else:
            data['ultimo_curso_turma'] = self.instance.ct
            data['curso_turma'] = None

        return data

