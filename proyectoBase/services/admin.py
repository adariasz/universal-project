from django.contrib import admin
from .models import Category, Subcategory, Service

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Subcategory)
class SubcategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description',)
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'description', 'category', 'subcategory', 'price', 'active')
    list_editable = ['price', 'active']
    prepopulated_fields = {'slug': ('name',)}
    list_filter = ['active', 'category', 'subcategory']

