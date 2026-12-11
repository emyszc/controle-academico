
from django.shortcuts import render, redirect, reverse


def index(request):
    if not request.user.is_authenticated:
        return redirect('login')

    return render(request, '404.html', {
        'links': [
            { 'label': 'Início', 'url': reverse('index') },
            { 'label': 'Disciplina', 'url': None },
        ]
    })


