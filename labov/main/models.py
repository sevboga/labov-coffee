from django.db import models
from django.core.validators import MinLengthValidator
from django.shortcuts import render


# incoming message from the contact page | validations (min, max characters and email check) are done here

class ContactMessage(models.Model):
    name = models.CharField(max_length=30, validators=[MinLengthValidator(3)])
    email = models.EmailField()
    subject = models.CharField(max_length=100, validators=[MinLengthValidator(3)])
    message = models.TextField(max_length=2000, validators=[MinLengthValidator(10)])
    # the date & time will be auto stored
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name}: {self.subject}"

#menu section
class MenuCategory(models.Model):
    name = models.CharField(max_length=50)
    icon = models.CharField(max_length=50, blank=True)
    notes = models.TextField(max_length=200, blank=True)

    def __str__(self):
        return self.name

#menu item
class MenuItem(models.Model):
    #category items
    category = models.ForeignKey(MenuCategory, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=100)
    description = models.TextField(max_length=200, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    #applied to the double, the rest empty
    price_double = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    def __str__(self):
        return f"{self.name}: {self.category}"

# the categories are taken from the database following with their items and they are sent to the temolate
def menu(request):
    return render(request, 'main/menu.html', {
        'categories': MenuCategory.objects.all(),
    })

