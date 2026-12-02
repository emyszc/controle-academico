from django.contrib import messages
from django.shortcuts import render, redirect
from django.http import HttpRequest, HttpResponseNotAllowed

from src.forms import UserForm, UserPasswordForm


def formulario(request: HttpRequest):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'GET':
        form = UserForm(instance=request.user)

        return render(request, 'users/formulario.html', { 'form': form })

    if request.method == 'POST':
        form = UserForm(request.POST, request.FILES, instance=request.user)

        if form.is_valid():
            form.save()

            messages.success(request, 'Informações alteradas com sucesso!')
            return render(request, 'users/formulario.html', { 'form': form })
        else:
            if form.errors:
                for campo, erros in form.errors.items():
                    for erro in erros:
                        messages.error(request, f'[{campo}] {erro}')

        return render(request, 'users/formulario.html', { 'form': form })

    return redirect('login')


def alterar_senha(request):
    if not request.user.is_authenticated:
        return redirect('login')

    if request.method == 'POST':
        form = UserPasswordForm(request.POST, instance=request.user)

        if form.is_valid():
            form.save()
            messages.success(request, 'Senha Alterada com Sucesso')
        else:
            if form.errors:
                for campo, erros in form.errors.items():
                    for erro in erros:
                        messages.error(request, f'[{campo}] {erro}')

        return redirect('/informacoes-pessoais/')

    return HttpResponseNotAllowed(['POST'])