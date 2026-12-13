from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.exceptions import PermissionDenied
from django.http import Http404

from eshop.models import Product, Category, SubCategory
from register.forms import RegisterForm, ProfileForm
from .forms import ProductForm, CategoryForm, SubCategoryForm, RoleForm

#the kind that can be maaged
KINDS = {
    'product': (Product, ProductForm),
    'category': (Category, CategoryForm),
    'subcategory': (SubCategory, SubCategoryForm),
}

#here its checked for permision if the user doesnt have onethen 403
def check(request,permission):
    if not request.user.has_perm(permission):
        raise PermissionDenied

#site admin

@login_required
def dashboard(request):
    check(request, 'eshop.view_product')
    return render(request, 'staff/dashboard.html', {
        'products': Product.objects.all().order_by('name'),
        'categories': Category.objects.all(),
        'subcategories': SubCategory.objects.all(),
        'users': User.objects.all().order_by('username'),
    })

#add or edit an existing product, category or sub-category
@login_required
def edit_item(request, kind, item_id=None):
    if kind not in KINDS:
        raise Http404
    model, form_class = KINDS[kind]
    item = None
    if item_id:
        item = get_object_or_404(model, id=item_id)
        check(request, f'eshop.change_{kind}')
    else:
        check(request, f'eshop.add_{kind}')
    if request.method == 'POST':
        #request.files are the uploaded photo
        form = form_class(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            messages.success(request, f'{form.instance} has been saved.')
            return redirect('staff:dashboard')
    else:
        form = form_class(instance=item)
    return render(request, 'staff/form.html', {'form': form, 'title': f'{"Edit" if item else "Add"} {kind}'})

#delete with post request
@login_required
def delete_item(request, kind, item_id):
    if kind not in KINDS:
        raise Http404
    model, form_class = KINDS[kind]
    check(request, f'eshop.delete_{kind}')
    item = get_object_or_404(model, id=item_id)
    if request.method == 'POST':
        item.delete()
        messages.success(request, f'{item.name} has been deleted.')
    return redirect('staff:dashboard')

#add or edit user and its privileges
@login_required
def edit_user(request, user_id=None):
    check(request, 'auth.change_user')
    account = get_object_or_404(User, id=user_id) if user_id else None
    form_class = ProfileForm if account else RegisterForm
    if request.method == 'POST':
        form = form_class(request.POST, instance=account)
        role_form = RoleForm(request.POST)
        if form.is_valid() and role_form.is_valid():
            account = form.save()
            account.groups.set([role_form.cleaned_data['role']])
            messages.success(request, f'{account.username} has been saved.')
            return redirect('staff:dashboard')
    else:
        form = form_class(instance=account)
        role_form = RoleForm(initial={'role': account.groups.first() if account else None})
    return render(request, 'staff/form.html', {'form': form, 'role_form': role_form, 'title': f'{"Edit" if account else "Add"} user'})
#delete user by admin
@login_required
def delete_user(request, user_id):
    check(request, 'auth.delete_user')
    account = get_object_or_404(User, id=user_id)
    if request.method == 'POST':
        if account == request.user:
            messages.error(request, 'You cannot delete your own account.')
        else:
            account.delete()
            messages.success(request, f'{account.username} has been deleted.')
    return redirect('staff:dashboard')
