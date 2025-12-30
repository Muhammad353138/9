from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """
    Пользовательская модель пользователя с типом: поставщик или потребитель
    """
    USER_TYPE_CHOICES = (
        ('supplier', 'Supplier'),  # Поставщик
        ('consumer', 'Consumer')   # Потребитель
    )
    user_type = models.CharField(max_length=8, choices=USER_TYPE_CHOICES)

class Warehouse(models.Model):
    """
    Модель Склада
    """
    name = models.CharField(max_length=100)

class Product(models.Model):
    """
    Модель Товара
    """
    name = models.CharField(max_length=100)
    warehouse = models.ForeignKey(Warehouse, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=0)