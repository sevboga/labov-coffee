from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ContactForm
from .models import MenuCategory

def home(request):
    return render(request, 'main/home.html')

#about page section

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


#contact page section

#send button


#working hours (like grid cards and carusel)
hours = [
    ('Monday', '06:30 – 19:00'),
    ('Tuesday', '06:30 – 19:00'),
    ('Wednesday', '06:30 – 19:00'),
    ('Thursday', '06:30 – 19:00'),
    ('Friday', '06:30 – 19:00'),
    ('Saturday', '08:00 – 19:00'),
    ('Sunday', '08:00 – 14:00'),
]



def contact(request):
    #sending the form
    if request.method == 'POST':
        form = ContactForm(request.POST)
        #validation from the server
        if form.is_valid():
            form.save()
            #the meassage is now saved through the model, and SQL injections are avoided
            messages.success(request, 'Thank you for your message!')
            #refreshing, to avoid resubmition
            return redirect('contact')
        # failed validation form
        else:
            messages.error(request, 'Your message was not sent. Please correct the fields bellow.')
    # clear form
    else:
        form = ContactForm()

    return render(request, 'main/contact.html', {
        'form': form,
        'hours': hours
    })

#menu page

def menu(request):
    return render(request, 'main/menu.html', {
        'categories': MenuCategory.objects.all(),
    })