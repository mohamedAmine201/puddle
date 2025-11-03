from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
  name = models.CharField(max_length=50)

  def __str__(self):
    return self.name 
  

class Item(models.Model):
  category = models.ForeignKey(Category, on_delete=models.CASCADE)
  owner = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
  name = models.CharField(max_length=50)
  description = models.TextField()
  price = models.DecimalField(max_digits=10, decimal_places=2)
  image = models.ImageField(upload_to='images/')
  created = models.DateTimeField(auto_now_add=True)
  is_sold = models.BooleanField(default=False)