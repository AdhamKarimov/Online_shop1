from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta
# Create your models here.
from product.models import Product

class User(AbstractUser):
    phone = models.CharField(max_length=13,null=True, blank=True)
    email = models.EmailField(unique=True)
    image = models.ImageField(upload_to='user_images/',null=True, blank=True)
    address = models.TextField(null=True, blank=True)


    def __str__(self):
        return self.username


class WishList(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE , related_name='wish_list')
    product = models.ForeignKey(Product,on_delete=models.CASCADE , related_name='wish_list1')

    def __str__(self):
        return f"{self.user.username} - {self.product.title}"

class Emailcode(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE,related_name='emailcode')
    code =models.CharField(max_length=6)
    created_at = models.DateTimeField(auto_now_add=True)
    is_activated = models.BooleanField(default=False)
    expires_at = models.DateTimeField(null=True,blank=True)


    def save(self, *args , **kwargs ):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(minutes=5)
        super(Emailcode,self).save(*args, **kwargs)
