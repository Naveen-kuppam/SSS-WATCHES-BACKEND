from django.db import models

class Watch(models.Model):
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    gender = models.CharField(max_length=20, default="Men")   
    strap = models.CharField(max_length=30, default="Leather") 
    brand = models.CharField(max_length=50)
    price = models.IntegerField()
    oldPrice = models.IntegerField()
    discount = models.CharField(max_length=10)
    rating = models.FloatField()
    inStock = models.BooleanField(default=True)
    image = models.ImageField(upload_to="watches/")

    def __str__(self):
        return self.name

from django.contrib.auth.models import User

class LoginHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    login_time = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.CharField(max_length=255, null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.login_time}"

# models.py

from .models import Watch

class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    watch = models.ForeignKey(Watch, on_delete=models.CASCADE)
    product_id = models.IntegerField()  
    quantity = models.IntegerField(default=1)

    def save(self, *args, **kwargs):
        if self.watch:
            self.product_id = self.watch.id  
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} - {self.watch.name}"



