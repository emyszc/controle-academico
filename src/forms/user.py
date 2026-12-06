from django import forms
from django.contrib.auth import authenticate, hashers

from src.models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = (
            'first_name', 'last_name', 'username', 'data_nascimento',
            'email', 'cpf', 'foto', 'matricula'
        )


class UserPasswordForm(forms.ModelForm):
    password = forms.CharField(label='Senha')
    new_password = forms.CharField(required=False, label='Nova Senha')
    new_password_confirmation = forms.CharField(required=False, label='Confirmação da Nova Senha')

    class Meta:
        model = User
        fields = ('password', 'new_password', 'new_password_confirmation')

    def clean(self):
        data = super().clean().copy()

        password = data.pop('password', None)

        if not authenticate(username=self.instance.username, password=password):
            self.add_error('password', 'Senha atual incorreta')

        new_password = data.pop('new_password', '').strip()
        new_password_confirmation = data.pop('new_password_confirmation', '').strip()

        if new_password and new_password_confirmation:
            if new_password == new_password_confirmation:
                data['password'] = hashers.make_password(new_password)
            else:
                self.add_error('new_password', 'Senha e Confirmação de Senha não conferem')
        else:
            if not new_password:
                self.add_error('new_password', 'Este campo é obrigatório')

            if not new_password_confirmation:
                self.add_error('new_password_confirmation', 'Este campo é obrigatório')

        return data
