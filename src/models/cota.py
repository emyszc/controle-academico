
from django.db import models


class Cota(models.Model):
    nome = models.CharField()
    codigo = models.CharField(verbose_name='Código')
