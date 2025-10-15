from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.services_list, name='services_list'),
    path('<slug:category_slug>/', views.services_list, name='service_list_by_category'),
    path('<int:id>/<slug:service_slug>/', views.service_detail, name='service_detail'),
]
