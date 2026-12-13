from django import forms
from django.contrib.auth.models import Group
from eshop.models import Product, Category, SubCategory

#forms from the admin pages
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'subcategory', 'description', 'price', 'color', 'quantity', 'image']

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = SubCategory
        fields = ['category','name']

#user role we have admins, priveleges users, and users
class RoleForm(forms.Form):
    role = forms.ModelChoiceField(queryset=Group.objects.all())