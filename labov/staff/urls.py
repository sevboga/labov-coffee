from django.urls import path
from . import views

app_name = 'staff'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('analytics/', views.analytics, name='analytics'),
    path('analytics/data/', views.analytics_data, name='analytics_data'),
    path('add/<str:kind>/', views.edit_item, name='add_item'),
    path('edit/<str:kind>/<int:item_id>/', views.edit_item, name='edit_item'),
    path('delete/<str:kind>/<int:item_id>/', views.delete_item, name='delete_item'),
    path('users/add/', views.edit_user, name='add_user'),
    path('users/edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('users/delete/<int:user_id>/', views.delete_user, name='delete_user'),
]