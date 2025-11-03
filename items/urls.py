from . import views
from django.urls import path 

app_name = 'items'

urlpatterns = [
  path('<int:pk>/', views.item, name='item'),
  path('new/', views.newItem, name='new'),
  path('edit/<str:pk>/', views.updateItem, name='edit'),
]