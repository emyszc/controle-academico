from django.db import models
from django.contrib.auth.models import AbstractUser


def caminho_foto_servidor(usuario, nome_arquivo):
    return f'fotos-perfis/{usuario.pk}/{nome_arquivo}'


class User(AbstractUser):
    cpf = models.CharField(max_length=11, verbose_name='CPF')
    matricula = models.CharField(max_length=30, verbose_name='Matrícula')
    data_nascimento = models.DateField(null=True, blank=True, verbose_name='Data de Nascimento')
    foto = models.FileField(upload_to=caminho_foto_servidor, null=True, blank=True, verbose_name='Foto')

    def name(self):
        nome = ''

        if self.first_name:
            nome += self.first_name

        if self.last_name:
            nome += ' '
            nome += self.last_name.split(' ').pop()

        return nome if nome else self.username
