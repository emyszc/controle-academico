
from django.db import models
from django.contrib.auth.models import AbstractUser


def caminho_foto_servidor(usuario, nome_arquivo):
    return f'{usuario.matricula}/{nome_arquivo}'


class User(AbstractUser):
    cpf = models.CharField(max_length=11)
    matricula = models.CharField(max_length=30)
    data_nascimento = models.DateField(null=True, blank=True)
    foto = models.FileField(upload_to=caminho_foto_servidor, null=True, blank=True)
