from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category, Subcategory
# from cart.forms import CartAddProductForm


def product_list(request, category_slug=None):
    """
    Displays the list of products
    """
    category = None
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()
    products = Product.objects.filter(active=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        products = products.filter(category=category)
    return render(request, 'ecommerce/product/product_list.html', {'category': category,
                                                           'categories': categories,
                                                           'subcategories': subcategories,
                                                           'products': products})


def product_detail(request, id, product_slug):
    """
    Displays the details of a product
    """
    product = get_object_or_404(Product,
                                id = id,
                                slug=product_slug,
                                active=True)
    
    return render(request, 'ecommerce/product/product_detail.html', {'product': product})
    # cart_product_form = CartAddProductForm()
    # return render(request, 'ecommerce/product/product_detail.html', {'product': product,
    #                                                                  'cart_product_form': cart_product_form})

