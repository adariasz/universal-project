from django.urls import path
from . import views

app_name = 'cart'
urlpatterns = [
    path('', views.cart_detail, name='cart_detail'),
    path('add/service/<int:service_id>/', views.cart_add_service, name='cart_add_service'),
    path('add/product/<int:product_id>/', views.cart_add_product, name='cart_add_product'),
    path('remove/service/<int:service_id>/', views.cart_remove_service, name='cart_remove_service'),
    path('remove/product/<int:product_id>/', views.cart_remove_product, name='cart_remove_product'),
]