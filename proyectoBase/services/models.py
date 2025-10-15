from django.db import models
from django.urls import reverse

# ================ Category ================
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='categorias/', blank=True, null=True)

    def get_absolute_url(self):
        return reverse('services:service_list_by_category', args=[self.slug])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

# ================ Subcategory ================
class Subcategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        verbose_name_plural = 'Subcategories'
        ordering = ['name']

    def __str__(self):
        return self.name

# ================ Service ================
class Service(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    subcategory = models.ForeignKey(Subcategory, on_delete=models.CASCADE, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)

    def get_absolute_url(self):
        return reverse('services:service_detail', args=[self.id, self.slug])

    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name_plural = 'Services'
        ordering = ['name']

# =============== Service Images ===============
class ServiceImage(models.Model):
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='services/images/', blank=True, null=True)

    def __str__(self):
        return f"Imagen de {self.service.name}"