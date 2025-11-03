from django.shortcuts import render, redirect, get_object_or_404
from django.urls import resolve
from django.contrib.auth.decorators import login_required
from .forms import loginForm, CustomUserForm
from django.contrib.auth import login, logout, authenticate

from items.models import Item

def loginPage(request):
  form = loginForm()
  if request.method == 'POST':
    form = loginForm(request.POST)
    if form.is_valid():
      username = form.cleaned_data['username']
      password = form.cleaned_data['password']
      user = authenticate(request, username=username, password=password)

      if not user is None:
        user.save()
        login(request, user)
        return redirect('base:home')
      else:
        return redirect('accounts:login')
    else:
      print(form.errors)

  return render(request, 'accounts/login.html', {'form': form})




@login_required(login_url='accounts:login')
def logoutPage(request):
  logout(request)
  return redirect('base:home')




def registerPage(request):
  form = CustomUserForm()
  if request.method == 'POST':
    form = CustomUserForm(request.POST)
    if form.is_valid():
      form.save()
      return redirect('accounts:login')
    else:
      print(form.errors)

  return render(request, 'accounts/register.html', {'form': form})




@login_required(login_url='accounts:login')
def dashboard(request):
  items = Item.objects.filter(owner=request.user)

  return render(request, 'accounts/dashboard.html', {'items': items})