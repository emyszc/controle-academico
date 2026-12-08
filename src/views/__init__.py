
from django import forms
from django.contrib import messages
from django.http import HttpRequest
from django.shortcuts import render


def render_form_errors(request: HttpRequest, form: forms.ModelForm):
    if form.errors:
        for key, errors in form.errors.items():
            label = ''

            if key != '__all__':
                if field := form.fields.get(key):
                    label = field.label.title()
                else:
                    label = key.replace('_', ' ').title()

                label = f'[{label}]'

            for error in errors:
                messages.error(request, f'{label} {error}'.strip())


def not_found(request: HttpRequest):
    return render(request, '404.html', {
        'links': [
            { 'label': 'Perdido', 'url': None }
        ]
    })
