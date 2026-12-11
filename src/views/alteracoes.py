
import papertrail

from django.core.paginator import Paginator
from django.http import HttpRequest
from django.shortcuts import render, reverse

def index(request: HttpRequest):
    alteracoes = papertrail.filter(
        type__in=[
            'aluno-criado', 'aluno-editado', 'aluno-deletado',
            'turma-criada', 'documento-alterado', 'documento-anexado',
        ]
    ).order_by('-timestamp')
    paginator = Paginator(alteracoes, 15)
    page = paginator.page(request.GET.get('page', 1))

    return render(request, 'alteracoes/index.html', {
        'page': page,
        'links': [
            { 'url': reverse('index'), 'label': 'Início' },
            { 'url': None, 'label': 'Altrerações' },
        ]
    })

