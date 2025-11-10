from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    foreign_product = models.CharField(max_length=255)      # заграничный продукт
    domestic_analog = models.CharField(max_length=255)      # отечественный аналог
    product_type = models.CharField(max_length=100)         # тмп продукта
    properties = models.TextField(blank=True, null=True)    # свойства
    similar_components = models.TextField(blank=True, null=True)  # схожие компоненты

    def __str__(self):
        return self.foreign_product

# для избранных продуктов
class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} → {self.product.foreign_product}"