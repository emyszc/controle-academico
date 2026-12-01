
from django import forms

from src.models import User


class UserForm(forms.ModelForm):
    password = forms.CharField(required=False)
    password_confirmation = forms.CharField(required=False)

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'password', 'password_confirmation', 'email')
