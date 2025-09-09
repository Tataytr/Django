from django.db import models
import uuid

from django.contrib.auth.models import User

# Create your models here.

class Product(models.Model):

    name = models.CharField(max_length = 50)
    price = models.IntegerField()
    image = models.ImageField()

    def __str__(self):
        return self.name


class Cart(models.Model):

    user = models.ForeignKey(User, on_delete=models.CASCADE)

    complete = models.BooleanField(default = False)

    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False)


class CartItem(models.Model):
    product=models.ForeignKey(Product,on_delete=models.CASCADE,related_name='Items')    
    cart=models.ForeignKey(Cart,on_delete=models.CASCADE,related_name='cartItem')
    quantity=models.IntegerField(default=0)

    def __str__(self):
        return f"{self.product.name} (x{self.quantity})"