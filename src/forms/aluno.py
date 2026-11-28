
from django import forms

from src.models import Aluno


class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ('nome', 'email', 'matricula', 'data_nascimento', 'curso_turma')

    def clean_curso_turma(self):
        curso_turma = self.cleaned_data.get('curso_turma')

        if curso_turma:
            return curso_turma

        if self.instance and self.instance.curso_turma:
            return self.instance.curso_turma

        raise forms.ValidationError('Este campo é obrigatório.')


