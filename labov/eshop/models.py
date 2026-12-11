from django.db import models

#product of eshop
class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    #stock, changable by staff in management page
    quantity = models.PositiveIntegerField(default=0)
    #product image
    image = models.ImageField(upload_to='img/eshop/', blank=True)

    def __str__(self):
        return self.name
