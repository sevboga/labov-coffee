from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login_view'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout_view'),
]