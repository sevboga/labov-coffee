from django.contrib import admin
from .models import Category, SubCategory, Product, Order, OrderItem, Rating, ProductView, SearchQuery

#products with the main columns
class ProductAdmin(admin.ModelAdmin):
    list_display = ['name', 'subcategory', 'color', 'price', 'quantity']

admin.site.register(Category)
admin.site.register(SubCategory)
admin.site.register(Product, ProductAdmin)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(Rating)
admin.site.register(ProductView)
admin.site.register(SearchQuery)