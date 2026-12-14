from django.utils.http import url_has_allowed_host_and_scheme
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from eshop.views import  recommend
from .forms import RegisterForm, ProfileForm

#new registration

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            #new accounts have user permissions
            group, created = Group.objects.get_or_create(name='Users')
            user.groups.add(group)
            login(request, user)
            messages.success(request, f"Your account has been created! Welcome { user.username }!")
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, "register/register.html", {"form": form})

#login message

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back {user.username}!")
            #redirect the user to the page he was looking
            next_url = request.POST.get('next','')
            #this was used in order to avoid malicious perform open redirect attacks -- from outer source
            if url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})

#logout message
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.success(request, f"You have been logged out successfully!")
    return redirect('home')



#profile + dashboard, the user can see its own data
@login_required
def profile(request):
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, f"Your profile has been updated!")
            return redirect('home')
    else:
        form = ProfileForm(instance=request.user)
    return render(request, "register/profile.html",{
        "form": form,
        "orders": request.user.orders.all().order_by('-created_at'),
        "ratings": request.user.ratings.all().order_by('-created_at'),
        "views": request.user.product_views.all().order_by('-viewed_at')[:5],
        "recommended": recommend(request.user),
    })

#password change

#change password
@login_required
def change_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            messages.success(request, "Your password has been changed.")
            return redirect('profile')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, "register/change_password.html", {"form": form})