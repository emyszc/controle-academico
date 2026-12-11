
from django.db import models

from .aluno import Aluno


class Curso(models.Model):
    nome = models.CharField(verbose_name='Nome')
    codigo = models.CharField(verbose_name='Código')
    ativo = models.BooleanField(default=True, verbose_name='Ativo')
    matricula = models.CharField(verbose_name='Matrícula', null=True, blank=True)

    def curso_turmas(self):
        return self.cursoturma_set.order_by('ano', 'turma__nome').all()

    def alunos(self):
        return Aluno.objects.filter(curso_turma__curso_id=self.pk)
