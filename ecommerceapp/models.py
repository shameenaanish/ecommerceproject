from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Product(models.Model):
    prod_name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    prod_image = models.ImageField(upload_to="products/")
    stock = models.IntegerField(default=0)


class Cart(models.Model):
    product =  models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    @property
    def prod_total_price(self):
        return self.quantity * self.product.price
    
# class Checkout(models.Model):
#     cart_id = models.ForeignKey(Cart, on_delete=models.CASCADE)
#     full_name = models.CharField(max_length=50)
#     address = models.CharField(max_length=50)
#     city = models.CharField(max_length=10)
#     zip_code = models.IntegerField(max_length=10)


