from django.shortcuts import render

def index(request):
    return render(request, 'main/index.html')

#about page

#team cards & carusel stored in lists, html is written once with a for loop


team = [
    {'name': 'Joana', 'role': 'Your Barista', 'image': 'main/img/other/person.jpg',
     'text': 'The one who will make your morning coffee and make sure to feed you with our best homemade Pites and sandwiches.'},
    {'name': 'Menios', 'role': 'Your Barista and Delivery Guy', 'image': 'main/img/other/menios.jpg',
     'text': 'Menios is the one who will make sure your order will reach before your Hot coffee gets cold or your Cool coffee gets hot.'},
    {'name': 'The Family', 'role': 'Your Family', 'image': 'main/img/other/family.jpg',
     'text': 'The whole family united will be there serve you with the warmest family hug.'},
]

photos = [
    {'image': 'main/img/other/beverage.jpg', 'alt': 'Coffee, snacks and pastries',
     'title': 'Coffee & Fresh Treats', 'text': 'A little something for every part of your day.'},
    {'image': 'main/img/other/interior1.jpg', 'alt': 'Inside the LaBov',
     'title': 'Our Café', 'text': 'A welcoming place to stop by and take a break.'},
    {'image': 'main/img/other/koulouri1.jpg', 'alt': 'Freshly baked pastries at LaBov',
     'title': 'Fresh From the Oven', 'text': 'Enjoy our freshly prepared bakery treats.'},
    {'image': 'main/img/other/fruit.jpg', 'alt': 'Fresh fruit prepared for LaBov customers',
     'title': 'Fresh Choices', 'text': 'Something colorful and refreshing.'},
]

def about(request):
    return render(request, 'main/about.html', {
        'team': team,
        'photos': photos,
    })