from django.contrib.auth.models import Group, Permission

#the 3 roles of the site
users, created = Group.objects.get_or_create(name='Users')
privileged, created = Group.objects.get_or_create(name='Privileged Users')
admins, created = Group.objects.get_or_create(name='Administrators')

#privileged users
# can view, add and change products, categories and sub-categories
privileged.permissions.set(Permission.objects.filter(
    content_type__app_label='eshop',
    codename__in=['view_product', 'add_product', 'change_product',
                  'view_category', 'add_category', 'change_category',
                  'view_subcategory', 'add_subcategory', 'change_subcategory'],
))

#administrators
# can do everything in the shop, the menu, the messages and the users
admins.permissions.set(Permission.objects.filter(content_type__app_label__in=['eshop', 'main', 'auth']))

print(f"Done: {Group.objects.count()} roles.")