from django.shortcuts import render,  get_object_or_404
from .models import Service, Category, Subcategory
from cart.forms import CartAddProductForm

def service_list(request, category_slug=None):
    """
    Displays the list of services
    """
    category = None
    categories = Category.objects.all()
    subcategories = Subcategory.objects.all()
    services = Service.objects.filter(active=True)
    if category_slug:
        category = get_object_or_404(Category, slug=category_slug)
        services = services.filter(category=category)
    return render(request, 'services/service/service_list.html', {'category': category,
                                                           'categories': categories,
                                                           'subcategories': subcategories,
                                                           'services': services})
def service_detail(request, id, service_slug):
    """
    Displays the details of a service
    """
    service = get_object_or_404(Service,
                                id = id,
                                slug=service_slug,
                                active=True)
    cart_product_form = CartAddProductForm()
    return render(request, 'services/service/service_detail.html', {'service': service,
                                                                   'cart_product_form': cart_product_form})