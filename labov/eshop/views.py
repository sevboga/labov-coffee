from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from decimal import Decimal
from django.db.models import Q, Avg, Count
from django.http import JsonResponse
from .models import Product, Order, OrderItem, ProductView, Category, SearchQuery,Rating

#vat for the cart
VAT_RATE = Decimal('0.24')

#products from the database with search and filters
def product_list(request):
    products = Product.objects.all()
    search = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    subcategory = request.GET.get('subcategory', '')
    color = request.GET.get('color', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    #swapping prices if max is in min and min is in max then swap min in max
    if min_price.isdigit() and max_price.isdigit() and int(min_price) > int(max_price):
        min_price, max_price = max_price, min_price

    #name search and description + keeping the search
    if search:
        products = products.filter(Q(name__icontains=search) | Q(description__icontains=search))
        if request.user.is_authenticated:
            SearchQuery(terms=search, user=request.user).save()
        else:
            SearchQuery(terms=search).save()
    #ingoring the anything as an input except numbers
    if category.isdigit():
        products = products.filter(subcategory__category_id=category)
    if subcategory.isdigit():
        products = products.filter(subcategory_id=subcategory)
    if color:
        products = products.filter(color=color)
    if min_price.isdigit():
        products = products.filter(price__gte=min_price)
    if max_price.isdigit():
        products = products.filter(price__lte=max_price)

    return render(request, 'eshop/product_list.html', {
        'products': products,
        'categories': Category.objects.all(),
        'colors': Product.objects.exclude(color='').values_list('color', flat=True).distinct().order_by('color'),
        'search': search,
        'category': category,
        'subcategory': subcategory,
        'color': color,
        'min_price': min_price,
        'max_price': max_price,
    })

#wrong id = 404 and every visit to the product is logged
def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    my_rating = None
    if request.user.is_authenticated:
        ProductView(product=product, user=request.user).save()
        my_rating = Rating.objects.filter(product=product, user=request.user).first()
    else:
        ProductView(product=product).save()
    return render(request, 'eshop/product_detail.html',{
        'product': product,
        'rating': product.ratings.aggregate(average=Avg('stars'), count=Count('id')),
        'my_rating': my_rating,
        'recommended':recommend(request.user, product)
    })

#rating with js & errors, only from registered users
def rate_product(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Please log in to rate.'}, status=403)
    #to avoid get or delete methods
    if request.method != 'POST':
        return JsonResponse({'error': 'POST only.'}, status=405)
    stars = request.POST.get('stars', '')
    # only from 1 to 5 stars
    if stars not in ['1', '2', '3', '4', '5']:
        return JsonResponse({'error': 'Choose 1 to 5 stars.'}, status=400)

    # 1 rating per 1 user
    Rating.objects.update_or_create(user=request.user, product=product, defaults={'stars': int(stars)})
    rating = product.ratings.aggregate(average=Avg('stars'), count=Count('id'))
    return JsonResponse({'stars': int(stars), 'average': round(rating['average'], 1), 'count': rating['count']})

#recommendation
def recommend(user, product=None, limit=3):
    products = Product.objects.filter(quantity__gt=0)
    if product:
        products = products.exclude(id=product.id)
    #subcategories recommendation
    subcategories = []
    if product:
        subcategories.append(product.subcategory_id)
    if user.is_authenticated:
        subcategories += list(user.product_views.values_list('product__subcategory', flat=True))
        subcategories += list(user.ratings.filter(stars__gte=4).values_list('product__subcategory', flat=True))
        for search in user.searches.order_by('-searched_at')[:3]:
            subcategories += list(Product.objects.filter(name__icontains=search.terms).values_list('subcategory', flat=True))
    liked = products.filter(subcategory__in=subcategories)
    if liked.exists():
        products = liked
    #most viewed here
    return products.annotate(times_viewed=Count('views')).order_by('-times_viewed')[:limit]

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