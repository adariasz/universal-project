from django.db import models
from django.urls import reverse

# ================ Category ================
# Se define el modelo de categoría para los productos
class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='categorias/', blank=True, null=True)

    def get_absolute_url(self):
        return reverse('ecommerce:product_list_by_category', args=[self.slug])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Categories'
        ordering = ['name']

# ================ Subcategory ================
# Se define el modelo de subcategoría para los productos
class Subcategory(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Subcategories'
        ordering = ['name']


    def __str__(self):
        return self.name

# ================ Product ================
# Se define el modelo de producto
class Product(models.Model):
    TYPE_CHOICES = (
        ('product', 'Producto'),
        ('service', 'Servicio'),
    )
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='product')
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to='products/', blank=True, null=True)
    subcategory = models.ForeignKey(Subcategory, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    active = models.BooleanField(default=True)

    def get_absolute_url(self):
        return reverse('ecommerce:product_detail', args=[self.id, self.slug])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name_plural = 'Products'
        ordering = ['name']

# Imágenes de los productos
class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='products/images/')

    def __str__(self):
        return f'Imagen de {self.product.name}'
