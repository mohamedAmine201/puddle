from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from items.models import Category, Item



def home(request):
  new_items = Item.objects.order_by('-created')[:6]
  categories = Category.objects.all()[:6]

  context = {'new_items': new_items, 'categories': categories}
  return render(request, 'base/index.html', context)




def browse(request):
  items = Item.objects.all()
  categories = Category.objects.all()[:5]
  q = request.GET.get('q')
  category_id = request.GET.get('category')

  if q:
    items = items.filter(name__icontains=q)
  if category_id:
    category = get_object_or_404(Category, id=category_id)
    items = items.filter(category=category)

  paginator = Paginator(items, 4)
  page_number = request.GET.get('page')
  page_obj = paginator.get_page(page_number)

  context = {'page_obj': page_obj, 'categories': categories}
  return render(request, 'base/browse.html', context)