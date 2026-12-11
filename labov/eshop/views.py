from django.shortcuts import render, get_object_or_404
from .models import Product

#products from the database
def product_list(request):
    return render(request, 'eshop/product_list.html', {
        'products': Product.objects.all()
    })

#wrong id = 404
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'eshop/product_detail.html',{
        'product': product
    })