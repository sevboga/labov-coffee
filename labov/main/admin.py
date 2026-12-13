from django.contrib import admin
from .models import ContactMessage, MenuCategory, MenuItem

#contact messages visible to admin
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'subject', 'created_at']

admin.site.register(ContactMessage, ContactMessageAdmin)

#menu section
admin.site.register(MenuCategory)
admin.site.register(MenuItem)