from django.urls import path
from . import views

#links to pages {% url 'eshop...' %}
app_name = 'eshop'

urlpatterns = [
    path('', views.product_list, name='product_list'),
    path('<int:product_id>/', views.product_detail, name='product_detail'),
]