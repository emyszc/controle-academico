
from django.urls import reverse
import papertrail

from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponseNotAllowed

from src.forms import UserForm, UserPasswordForm
from src.views import render_form_errors


def formulario(request: HttpRequest):
    if not request.user.is_authenticated:
        return redirect('login')

    links = [
        { 'url': reverse('index'), 'label': 'Início' },
        { 'url': None, 'label': 'Informações Pessoais' }
    ]

    if request.method == 'GET':
        form = UserForm(instance=request.user)

        return render(request, 'users/formulario.html', { 'form': form, 'links': links })

    if request.method == 'POST':
        form = UserForm(request.POST, request.FILES, instance=request.user)

        if form.is_valid():
            form.save()

            papertrail.log(
                'usuario-alterado',
                f'Dados do Usuário alterado!',
                targets={ 'user': request.user },
                data=form.cleaned_data,
            )

            messages.success(request, 'Informações alteradas com sucesso!')
            return render(request, 'users/formulario.html', { 'form': form, 'links': links })
        else:
            render_form_errors(request, form)

        return render(request, 'users/formulario.html', { 'form': form, 'links': links })

    return redirect('login')


def alterar_senha(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = UserPasswordForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Senha Alterada com Sucesso')

            papertrail.log(
                'senha-alterada',
                f'Senha do Usuário alterada!',
                targets={ 'user': request.user },
                data=form.cleaned_data,
            )
        else:
            render_form_errors(request, form)

        return redirect('/informacoes-pessoais/')

    return HttpResponseNotAllowed(['POST'])
