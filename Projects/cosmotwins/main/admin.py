from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('foreign_product', 'domestic_analog', 'product_type', 'properties', 'similar_components')


