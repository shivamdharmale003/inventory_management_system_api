from django.core.validators import MinValueValidator
from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    stock_quantity = models.PositiveIntegerField(default=0, validators=[MinValueValidator(0)])
    low_stock_threshold = models.IntegerField(default=5, validators=[MinValueValidator(0)])

    def __str__(self):
        return self.name