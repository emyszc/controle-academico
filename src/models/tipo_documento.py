
from django.db import models

class TipoDocumento(models.Model):
    nome = models.CharField(verbose_name='Nome')
    obrigatorio = models.BooleanField(verbose_name='Obrigatório')
    arquivo_obrigatorio = models.BooleanField(verbose_name='Arquivo Obrigatório')
    codigo = models.CharField(verbose_name='Código')
