
from django.db import models

class Turma(models.Model):
    nome = models.CharField(verbose_name='Nome')
