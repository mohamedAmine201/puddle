from django.shortcuts import render, redirect, get_object_or_404 
from django.contrib.auth.decorators import login_required
from django.db.models import Q 

from .forms import itemForm, updateItemForm
from .models import Item


@login_required(login_url='account:login')
def newItem(request):
  form = itemForm()
  if request.method == 'POST':
    form = itemForm(request.POST, request.FILES)
    if form.is_valid():
      item = form.save(commit=False)
      item.owner = request.user 
      item.save()
      return redirect('items:item', pk=item.id)
    else:
      print(form.errors)
      return redirect('items:new')
  
  context = {'form': form}
  return render(request, 'items/new.html', context)





def item(request, pk):
  item = get_object_or_404(Item, id=pk)
  related_items = Item.objects.filter(Q(owner=item.owner) | Q(category=item.category)).exclude(id=item.id)

  context = {'item': item, 'related_items': related_items}
  return render(request, 'items/item.html', context)




@login_required(login_url='account:login')
def updateItem(request, pk):
  form = updateItemForm()
  if request.method == 'POST':
    form = updateItemForm(request.POST, request.FILES)
    if form.is_valid():
      item = form.save(commit=False)
      item.owner = request.user 
      item.save()
      return redirect('items:item', pk=item.id)
    else:
      print(form.errors)
      return redirect('items:edit', pk=item.id)

  context = {'form': form}
  return render(request, 'items/new.html', context)




@login_required(login_url='account:login')
def deleteItem(request, pk):
  item = get_object_or_404(Item, id=pk)
  item.delete()
  return redirect('base:home')