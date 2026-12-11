from django.contrib import admin
from .models import ContactMessage

#contact messages visible to admin
admin.site.register(ContactMessage)