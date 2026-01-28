from django.db import models
from django.contrib.auth.models import User
#create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description = models.TextField()

    def __str__(self):
        return self.name

class Cart(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.product.name}-{self.user.username}"

class Order(models.Model):
    user=models.ForeignKey(User, on_delete=models.CASCADE)
    total_price=models.FloatField()
    created_at=models.DateTimeField(auto_now_add=True)
    payment_id=models.CharField(max_length=200, null=True, blank=True)
    paid=models.BooleanField(default=False)

    def __str__(self):
        return str(self.id)

