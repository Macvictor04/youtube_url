from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class VideoForm(forms.Form):
    youtube_url = forms.URLField()

class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2', 'email']

class LoginForm(forms.Form):
    username = forms.CharField(max_length=50)
    password = forms.CharField(widget=forms.PasswordInput)