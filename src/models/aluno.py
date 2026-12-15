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
    __serializado = None

    nome = models.CharField(max_length=150, verbose_name='Nome Completo')
    email = models.EmailField(unique=True, verbose_name='E-mail')
    matricula = models.CharField(max_length=20, unique=True, verbose_name='Matrícula')
    data_nascimento = models.DateField(verbose_name='Data de Nascimento')
    ativo = models.BooleanField(default=True, verbose_name='Matrícula Ativa')
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado Em')
    curso_turma = models.ForeignKey('CursoTurma', models.PROTECT, null=True, blank=True, verbose_name='Curso/Turma')
    ultimo_curso_turma = models.ForeignKey('CursoTurma', models.PROTECT, null=True, blank=True, related_name='alunos_nao_matriculados')
    situacao = models.CharField(max_length=1, choices=SituacaoAluno, default=SituacaoAluno.REGULAR, verbose_name='Situção')
    matriculado_presencialmente = models.BooleanField(default=False)
    ano_ingresso = models.IntegerField(verbose_name='Ano de Ingresso')
    ano_formacao = models.IntegerField(verbose_name='Ano de Formação', null=True, blank=True)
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

    @property
    def ct(self):
        return self.curso_turma or self.ultimo_curso_turma

    def idade(self):
        agora = timezone.now()

        anos = agora.year - self.data_nascimento.year

        if self.data_nascimento.month > agora.month:
            anos -= 1
        elif self.data_nascimento == agora.month and self.data_nascimento.day > agora.day:
            anos -= 1

        return anos

    def situacao_documental(self):
        self.__docs_obrigatorios_total = TipoDocumento.objects.filter(obrigatorio=True).count()

        self.__docs_enviados = self.documento_set.count()
        self.__docs_obrigatorios_enviados = self.documento_set.filter(tipo__obrigatorio=True).count()

        self.__codigos_documentos_extras = []
        self.__codigos_documentos_opcionais = [ 'foto', 'nascimento' ]

        if self.idade() >= 18:
            self.__docs_obrigatorios_total += 2

            codigos_documentos_maioridade = ['quitacao_eleitoral', 'titulo_eleitoral']
            self.__codigos_documentos_extras.extend(codigos_documentos_maioridade)

            self.__docs_obrigatorios_enviados += self.documento_set.filter(
                tipo__codigo__in=codigos_documentos_maioridade
            ).count()

            if self.sexo == 'M':
                self.__docs_obrigatorios_total += 1

                codigo_documento_maioridade_masculino = 'quitacao_militar'
                self.__codigos_documentos_extras.append(codigo_documento_maioridade_masculino)

                self.__docs_obrigatorios_enviados += self.documento_set.filter(
                    tipo__codigo=codigo_documento_maioridade_masculino
                ).count()

        if codigo_cota := self.cota and self.cota.codigo:
            if codigo_cota in ['baixa_renda', 'pcd']:
                self.__docs_obrigatorios_total += 1
                codigo_documento = 'laudo_medico' if codigo_cota == 'pcd' else 'renda'

                self.__codigos_documentos_extras.append(codigo_documento)

                self.__docs_obrigatorios_enviados += self.documento_set.filter(
                    tipo__codigo=codigo_documento
                ).count()

        documentos_enviados = self.documento_set.filter(
            tipo__codigo__in=self.__codigos_documentos_opcionais
        ) | self.documento_set.filter(
            tipo__codigo__in=self.__codigos_documentos_extras
        ) | self.documento_set.filter(
            tipo__obrigatorio=True
        )

        tipos_documento_enviavel = TipoDocumento.objects.filter(
            codigo__in=self.__codigos_documentos_opcionais
        ) | TipoDocumento.objects.filter(
            codigo__in=self.__codigos_documentos_extras
        ) | TipoDocumento.objects.filter(
            obrigatorio=True
        )

        tipos_documento_enviavel_enviados = TipoDocumento.objects.filter(
            id__in=documentos_enviados.values_list('tipo__id', flat=True)
        )

        self.__docs_total = tipos_documento_enviavel.count()

        if not tipos_documento_enviavel.difference(tipos_documento_enviavel_enviados):
            situacao = 'completo'
        elif self.__docs_obrigatorios_enviados == self.__docs_obrigatorios_total:
            situacao = 'apto'
        else:
            situacao = 'pendente'

        return situacao

    def resumo_dados(self):
        resumo_dados = ''
        resumo_dados += ' '.join(map(lambda doc: doc.informacao.lower(), self.documento_set.exclude(informacao=None)))
        resumo_dados += ' '.join([self.nome.lower(), self.email.lower(), self.matricula.lower()])

        return resumo_dados

    def tabela_documentos(self):
        documentos = []

        tipos_documentos_obrigatorios = TipoDocumento.objects.filter(models.Q(obrigatorio=True) | models.Q(codigo__in=self.__codigos_documentos_extras))
        tipos_documentos_nao_obrigatorios = TipoDocumento.objects.filter(codigo__in=self.__codigos_documentos_opcionais)
        tipos_documentos_nao_aplicaveis = TipoDocumento.objects.difference(tipos_documentos_obrigatorios | tipos_documentos_nao_obrigatorios)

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

        for tipo_documento in tipos_documentos_nao_aplicaveis:
            documentos.append({
                'nome': tipo_documento.nome,
                'obrigatorio': None,
                'enviado': self.documento_set.filter(tipo__id=tipo_documento.pk).exists()
            })

        documentos.sort(key=lambda documento: not documento['obrigatorio'])

        return documentos

    def serializado(self, incluir_tabela_documentos = False):
        if self.__serializado:
            return self.__serializado

        situacao = self.situacao_documental()

        documentos = self.tabela_documentos() if incluir_tabela_documentos else []

        self.__serializado = {
            'biblioteca': True,
            'curso': self.ct.curso.nome,
            'curso_id': str(self.ct.curso.id),
            'disciplina': True,
            'docs': self.documento_set.count(),
            'docs_total': self.__docs_total,
            'docs_obrigatorios_enviados': self.__docs_obrigatorios_enviados,
            'documentos': documentos,
            'matricula': self.matricula,
            'nome': self.nome,
            'situacao': situacao,
            'turma': f'{self.ct.ano}º Ano - Turma {self.ct.turma.nome}',
            'turma_id': str(self.ct.turma.id),
            'resumo_dados': self.resumo_dados(),
            'curso_turma_id': str(self.ct.id),
            'situacao_matricula': self.get_situacao_display(),
        }

        return self.__serializado

    def serializar(self):
        self.serializado()

        return self

