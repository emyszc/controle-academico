
from django.http import FileResponse
from django.shortcuts import render, redirect

from src.services import RelatorioTurma
from src.models import CursoTurma


def index(request):
    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, 'turmas/index.html')

def relatorio(request, pk):
    if not request.user.is_authenticated:
        return redirect('login')

    if curso_turma := CursoTurma.objects.filter(pk=pk).first():
        buffer = RelatorioTurma.gerar_pdf(curso_turma)

        return FileResponse(buffer, filename=f'{curso_turma.pk}.pdf')

    return redirect('not_found')
