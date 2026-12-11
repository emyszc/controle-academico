"""
URL configuration for controle_academico project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.conf import settings
from django.conf.urls import static
from django.urls import path, re_path

from src.views import \
    not_found, \
    alteracoes, \
    alunos, \
    autenticacao, \
    biblioteca, \
    disciplina, \
    pendencias, \
    turmas, \
    cursos, \
    users

urlpatterns = [
    path('', autenticacao.login, name='index'),
    path('admin/', admin.site.urls, name='admin'),
    path('alunos/', alunos.cadastrar_aluno, name='cadastrar_aluno'),
    path('alunos/<str:matricula>/', alunos.aluno, name='aluno'),
    path('alunos/<str:matricula>/enviar_documento/', alunos.enviar_documento, name='enviar_documento'),
    path('alunos/<str:matricula>/deletar/', alunos.deletar, name='deletar_aluno'),
    path('alunos/<str:matricula>/dados_academicos/', alunos.atualizar_dados_academicos, name='atualizar_dados_academicos'),
    path('alunos/<str:matricula>/relatorio/', alunos.relatorio, name='relatorio_aluno'),
    path('login/', autenticacao.login, name='login'),
    path('biblioteca/', biblioteca.index, name='biblioteca'),
    path('disciplina/', disciplina.index, name='disciplina'),
    path('pendencias/', pendencias.index, name='pendencias'),
    path('turmas/', turmas.index, name='turmas'),
    path('turmas/<int:pk>/relatorio/', turmas.relatorio, name='relatorio_turma'),
    path('cursos/', cursos.cursos, name='cursos'),
    path('cursos/<str:codigo>/', cursos.curso, name='curso'),
    path('cadastro/', autenticacao.cadastro, name='cadastro'),
    path('sair/', autenticacao.sair, name='sair'),
    path('informacoes-pessoais/', users.formulario, name='informacoes_pessoais'),
    path('alterar-senha/', users.alterar_senha, name='alterar_senha'),
    path('alteracoes/', alteracoes.index, name='alteracoes'),
]

urlpatterns += static.static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    re_path(r'.*/', not_found, name='not_found'),
]
