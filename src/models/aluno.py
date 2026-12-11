from django.db import models
from django.utils import timezone

from .tipo_documento import TipoDocumento

STATUS_ALUNO = ['Regular', 'Evadido', 'Transferido', 'Formado', 'Cancelado']

class SituacaoAluno(models.TextChoices):
    REGULAR = 'R', 'Regular'
    EVADIDO = 'E', 'Evadido'
    CANCELADO = 'C', 'Cancelado'
    TRANSFERIDO = 'T', 'Transferido'
    FORMADO = 'F', 'Formado'


class SexoChoices(models.TextChoices):
    MASCULINO = 'M', 'Masculino'
    FEMININO = 'F', 'Feminino'
    NAO_IDENTIFICADO = 'N', 'Não Identificado'


class Aluno(models.Model):
    nome = models.CharField(max_length=150, verbose_name='Nome Completo')
    email = models.EmailField(unique=True, verbose_name='E-mail')
    matricula = models.CharField(max_length=20, unique=True, verbose_name='Matrícula')
    data_nascimento = models.DateField(verbose_name='Data de Nascimento')
    ativo = models.BooleanField(default=True, verbose_name='Matrícula Ativa')
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado Em')
    curso_turma = models.ForeignKey('CursoTurma', models.PROTECT, null=True, blank=True, verbose_name='Curso/Turma')
    situacao = models.CharField(max_length=1, choices=SituacaoAluno, default=SituacaoAluno.REGULAR, verbose_name='Situção')
    matriculado_presencialmente = models.BooleanField(default=False)
    ano_ingresso = models.IntegerField(verbose_name='Ano de Ingresso')
    cota = models.ForeignKey('Cota', null=True, blank=True, on_delete=models.PROTECT)
    sexo = models.CharField(max_length=1, choices=SexoChoices, default=SexoChoices.NAO_IDENTIFICADO)

    class Meta:
        verbose_name = 'Aluno'
        verbose_name_plural = 'Alunos'
        ordering = ['nome']

    def __str__(self):
        return f'{self.nome} ({self.matricula})'
   
    def foto_3x4(self):
        if foto := self.documento_set.filter(tipo__nome='Foto 3x4').first():
            if foto.arquivo:
                return foto.arquivo.url

    def idade(self):
        agora = timezone.now()

        anos = agora.year - self.data_nascimento.year

        if self.data_nascimento.month > agora.month:
            anos -= 1
        elif self.data_nascimento == agora.month and self.data_nascimento.day > agora.day:
            anos -= 1

        return anos

    def serializado(self, docs_total = None, incluir_tabela_documentos = False):
        if docs_total is None:
            docs_total = TipoDocumento.objects.count()

        docs_obrigatorios_total = TipoDocumento.objects.filter(obrigatorio=True).count()

        docs_enviados = self.documento_set.count()
        docs_obrigatorios_enviados = self.documento_set.filter(tipo__obrigatorio=True).count()

        codigos_documentos_extras = []

        if self.idade() >= 18:
            docs_obrigatorios_total += 2

            codigos_documentos_maioridade = ['quitacao_eleitoral', 'titulo_eleitoral']
            codigos_documentos_extras.extend(codigos_documentos_maioridade)

            docs_obrigatorios_enviados += self.documento_set.filter(
                tipo__codigo__in=codigos_documentos_maioridade
            ).count()

            if self.sexo == 'M':
                docs_obrigatorios_total += 1

                codigo_documento_maioridade_masculino = 'quitacao_militar'
                codigos_documentos_extras.append(codigo_documento_maioridade_masculino)

                docs_obrigatorios_enviados += self.documento_set.filter(
                    tipo__codigo=codigo_documento_maioridade_masculino
                ).count()

        if codigo_cota := self.cota and self.cota.codigo:
            if codigo_cota in ['baixa_renda', 'pcd']:
                docs_obrigatorios_total += 1
                codigo_documento = 'laudo_medico' if codigo_cota == 'pcd' else 'renda'

                codigos_documentos_extras.append(codigo_documento)

                docs_obrigatorios_enviados += self.documento_set.filter(
                    tipo__codigo=codigo_documento
                ).count()
    
        if docs_enviados == docs_total:
            situacao = 'completo'
        elif docs_obrigatorios_enviados == docs_obrigatorios_total:
            situacao = 'apto'
        else:
            situacao = 'pendente'
    
        resumo_dados = ''
        resumo_dados += ' '.join(map(lambda doc: doc.informacao.lower(), self.documento_set.exclude(informacao=None)))
        resumo_dados += ' '.join([self.nome.lower(), self.email.lower(), self.matricula.lower()])

        documentos = []

        if incluir_tabela_documentos:
            tipos_documentos_obrigatorios = TipoDocumento.objects.filter(models.Q(obrigatorio=True) | models.Q(codigo__in=codigos_documentos_extras))
            tipos_documentos_nao_obrigatorios = TipoDocumento.objects.exclude(id__in=tipos_documentos_obrigatorios.values_list('id', flat=True))

            for tipo_documento in tipos_documentos_obrigatorios:
                documentos.append({
                    'nome': tipo_documento.nome,
                    'obrigatorio': True,
                    'enviado': self.documento_set.filter(tipo__id=tipo_documento.pk).exists()
                })

            for tipo_documento in tipos_documentos_nao_obrigatorios:
                documentos.append({
                    'nome': tipo_documento.nome,
                    'obrigatorio': False,
                    'enviado': self.documento_set.filter(tipo__id=tipo_documento.pk).exists()
                })

            documentos.sort(key=lambda documento: not documento['obrigatorio'])

        return {
            'biblioteca': True,
            'curso': self.curso_turma.curso.nome,
            'curso_id': str(self.curso_turma.curso.id),
            'disciplina': True,
            'docs': self.documento_set.count(),
            'docs_total': docs_total,
            'docs_obrigatorios_enviados': docs_obrigatorios_enviados,
            'documentos': documentos,
            'matricula': self.matricula,
            'nome': self.nome,
            'situacao': situacao,
            'turma': f'{self.curso_turma.ano}º ano - Turma {self.curso_turma.turma.nome}',
            'turma_id': str(self.curso_turma.turma.id),
            'resumo_dados': resumo_dados,
            'curso_turma_id': str(self.curso_turma.id),
            'situacao_matricula': self.get_situacao_display(),
        }
