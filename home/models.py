from django.db import models

# Create your models here.

class Category(models.Model):
    name=models.CharField(max_length=100)

    def __str__(self):
        return self.name
    


class Product(models.Model):
    name=models.CharField(max_length=100)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    image=models.ImageField(upload_to='products/')
    desc=models.CharField(max_length=500)
    stock=models.PositiveIntegerField()
    manu=models.CharField(max_length=50)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)