from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.


# foydalanuvchidan ma'lumot olish qismi
class CustomUser(AbstractUser):
    GENDER_CHOICES = [
        ('', 'Variantni tanlang'),
        ('erkak', 'Erkak'),
        ('ayol', 'Ayol'),
    ]
    age=models.PositiveIntegerField(null=True,blank=True)
    # null bu null bu maydon bo'sh qolishi mumkin - bazada
    # blank bu maydon to'ldirkilmasdan qolishi mumkin- yuborishda
    gender=models.CharField(max_length=10,choices=GENDER_CHOICES,blank=False)


