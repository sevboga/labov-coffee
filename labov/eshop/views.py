from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from .models import Product, Order, OrderItem, ProductView

#vat for the cart
VAT_RATE = Decimal('0.24')

#products from the database
def product_list(request):
    return render(request, 'eshop/product_list.html', {
        'products': Product.objects.all()
    })

#wrong id = 404, visited item is logged
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.user.is_authenticated:
        ProductView(product=product, user=request.user).save()
    else:
        ProductView(product=product).save()
    return render(request, 'eshop/product_detail.html',{
        'product': product
    })

#cart sesion

#cart page, products in it with totals and subtotal
def get_cart(request):
    cart_items = request.session.get('cart', {})
    items = []
    total = Decimal ('0.00')
    for product in Product.objects.filter(id__in=cart_items.keys()):
        quantity = cart_items[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal
        items.append({'product': product, 'quantity': quantity, 'subtotal': subtotal})
    return items, total

#products with total and subtotal
def cart(request):
    items, total = get_cart(request)
    net = (total / (1 + VAT_RATE)).quantize(Decimal('0.01'))
    vat = total - net
    return render(request, 'eshop/cart.html',{
        'items': items,
        'total': total,
        'net': net,
        'vat': vat,
    })

#chekout
@login_required
def checkout(request):
    if request.method == 'POST':
        items, total = get_cart(request)
        if not items:
            messages.error(request, 'Your cart is empty.')
            return redirect('eshop:cart')
        for item in items:
            if item['quantity'] > item['product'].quantity:
                messages.error(request, f"Only {item['product'].quantity} pieces of {item['product'].name} are left.")
                return redirect('eshop:cart')
        #stock check before reducing it
        order = Order(user=request.user, total=total)
        order.save()
        for item in items:
            product = item['product']
            OrderItem(order=order, product=product, quantity=item['quantity'], price=product.price).save()
            product.quantity -= item['quantity']
            product.save()
        request.session['cart'] = {}
        messages.success(request, f' Thank you! Your order #{order.id} has been placed successfully.')
        return redirect('profile')
    return redirect('eshop:cart')


#add to cart

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        cart_items = request.session.get('cart', {})
        key = str(product.id)
        in_cart = cart_items.get(key, 0)
        if in_cart < product.quantity:
            cart_items[key] = in_cart + 1
            request.session['cart'] = cart_items
            messages.success(request, f'{product.name} is added to cart.')
        else:
            messages.error(request, f'We are sorry there is no more {product.name} in stock.')
    return redirect('eshop:cart')

#remove from the cart

def remove_from_cart(request, product_id):
    if request.method == 'POST':
        cart_items = request.session.get('cart', {})
        key = str(product_id)
        if key in cart_items:
            cart_items[key] -= 1
            #when 0 is reached then remove product
            if cart_items[key] <= 0:
                del cart_items[key]
            request.session['cart'] = cart_items
    return redirect('eshop:cart')

#efficient number box
def update_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if request.method == 'POST':
        cart_items = request.session.get('cart', {})
        key = str(product.id)
        #validation check
        try:
            quantity = int(request.POST.get('quantity', 0))
        except ValueError:
            messages.error(request, 'Please enter a number.')
            return redirect('eshop:cart')
        # if 0 it removes it
        if quantity <= 0:
            cart_items.pop(key, None)
        #exceeding the stock
        elif quantity > product.quantity:
            cart_items[key] = product.quantity
            messages.error(request, f'Only {product.quantity} pieces of {product.name} are in stock.')
        else:
            cart_items[key] = quantity
        request.session['cart'] = cart_items
    return redirect('eshop:cart')