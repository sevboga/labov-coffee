from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

#main category
class Category(models.Model):
    name = models.CharField(max_length = 50)
    class Meta:
        verbose_name_plural = "categories"

    def __str__(self):
        return self.name

#subcategory
class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete = models.CASCADE, related_name = 'subcategory')
    name = models.CharField(max_length = 50)
    class Meta:
        verbose_name_plural = "sub categories"

    def __str__(self):
        return f'{self.category} > {self.name}'

#product of eshop
class Product(models.Model):
    subcategory = models.ForeignKey(SubCategory, on_delete = models.CASCADE, related_name = 'products', null=True, blank=True)
    name = models.CharField(max_length = 100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2, validators=[MinValueValidator(0.01)])
    color = models.CharField(max_length = 20, blank = True)
    #stock
    quantity = models.PositiveIntegerField(default = 0)
    #uploaded photo
    image = models.ImageField(upload_to = 'img/eshop/', blank = True)

    def __str__(self):
        return self.name

#checkout
class Order(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "orders")
    created_at = models.DateTimeField(auto_now_add = True)
    total = models.DecimalField(max_digits=8, decimal_places=2)

    def __str__(self):
        return f"Order {self.id} by {self.user}"

#live pricing of the order
class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete = models.CASCADE, related_name = "items")
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "order_items")
    quantity = models.PositiveIntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)

    def __str__(self):
        return f"Item {self.quantity} x {self.product.name} (order{self.order.id})"

#rating (1 to 5)
class Rating(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "ratings")
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "ratings")
    stars = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"Rating {self.product.name} by {self.user}"

#times a product was opened
class ProductView(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "product_views", null = True, blank = True)
    product = models.ForeignKey(Product, on_delete = models.CASCADE, related_name = "views")
    viewed_at = models.DateTimeField(auto_now_add = True)

    def __str__(self):
        return f"{self.product.name} viewed by {self.user}"

#each search
class SearchQuery(models.Model):
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "searches", null = True, blank = True)
    terms = models.TextField(max_length = 100)
    searched_at = models.DateTimeField(auto_now_add = True)
    class Meta:
        verbose_name_plural = "search queries"

    def __str__(self):
        return self.terms
