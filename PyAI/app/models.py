from django.db import models

# Create your models here.

class AppUser(models.Model):
    fullname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=25)
    created_at = models.DateTimeField(auto_now_add=True)

