
from django.conf import settings
from django.db import models


def caminho_documento_aluno(documento, nome_arquivo):
    if '.' in nome_arquivo:
        extensao = f'.{nome_arquivo.split('.')[-1]}'
    else:
        extensao = ''

    return f'documentos-alunos/{documento.aluno.id}/{documento.tipo.codigo}{extensao}'


class Documento(models.Model):
    aluno = models.ForeignKey('Aluno', models.CASCADE, verbose_name='Aluno')
    tipo = models.ForeignKey('TipoDocumento', models.PROTECT, verbose_name='Tipo')
    informacao = models.CharField(blank=True, null=True, verbose_name='Informação')
    arquivo = models.FileField(upload_to=caminho_documento_aluno, blank=True, null=True, verbose_name='Arquivo')
    criado_em = models.DateTimeField(auto_now_add=True, verbose_name='Criado Em')
    modificado_em = models.DateTimeField(auto_now=True, verbose_name='Modificado Em')
    criado_por = models.ForeignKey(settings.AUTH_USER_MODEL, models.SET_NULL, null=True, blank=True, related_name='%(class)s_criados', verbose_name='Criado Por')
    modificado_por = models.ForeignKey(settings.AUTH_USER_MODEL, models.SET_NULL, null=True, blank=True, related_name='%(class)s_modificados', verbose_name='Modificado Por')
