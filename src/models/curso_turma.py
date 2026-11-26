
from django.db import models

from .tipo_documento import TipoDocumento


class CursoTurma(models.Model):
    ano = models.IntegerField()
    turma = models.ForeignKey('Turma', on_delete=models.PROTECT)
    curso = models.ForeignKey('Curso', on_delete=models.PROTECT)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['ano', 'turma_id', 'curso_id'],
                name='curso_turma_ano',
            )
        ]

    def alunos_serializados(self):
        docs_total = TipoDocumento.objects.count()
        docs_obrigatorios_total = TipoDocumento.objects.filter(obrigatorio=True).count()

        return map(
            lambda aluno: aluno.serializado(docs_total, docs_obrigatorios_total),
            self.aluno_set.order_by('nome').all()
        )
