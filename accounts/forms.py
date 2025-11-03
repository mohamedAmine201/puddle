from django.forms import ModelForm
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class loginForm(forms.Form):
  username = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'placeholder': 'Your username'}))
  password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Your password'}))


class CustomUserForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Your email'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
      super(CustomUserForm, self).__init__(*args, **kwargs)
      self.fields['username'].widget.attrs.update({
          'placeholder': 'Your username'
      })
      self.fields['password1'].widget.attrs.update({
          'placeholder': 'Your password'
      })
      self.fields['password2'].widget.attrs.update({
          'placeholder': 'Repeat password'
      })
