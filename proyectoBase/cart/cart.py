from decimal import Decimal
from django.conf import settings
from ecommerce.models import Product
from services.models import Service

class Cart:
    def __init__(self, request):
        """
        Initialize the cart.
        """
        self.session = request.session
        cart = self.session.get(settings.CART_SESSION_ID)
        if not cart:
            # save an empty cart in the session
            cart = self.session[settings.CART_SESSION_ID] = {}
            cart['products'] = {}
            cart['services'] = {}
        self.cart = cart
        
    
    # Add product to the cart
    def add_product(self, product, quantity=1, override_quantity=False):
        """
        Add a product to the cart or update its quantity.
        """
        product_id = str(product.id)
        if product_id not in self.cart['products']:
            self.cart['products'][product_id] = {'quantity': 0,
                                     'price': str(product.price)}
        if override_quantity:
            self.cart['products'][product_id]['quantity'] = quantity
        else:
            self.cart['products'][product_id]['quantity'] += quantity
        self.save()

    # Add service to the cart
    def add_service(self, service, quantity=1, override_quantity=False):
        """
        Add a service to the cart or update its quantity.
        """
        service_id = str(service.id)
        if service_id not in self.cart['services']:
            self.cart['services'][service_id] = {'quantity': 0,
                                     'price': str(service.price)}
        if override_quantity:
            self.cart['services'][service_id]['quantity'] = quantity
        else:
            self.cart['services'][service_id]['quantity'] += quantity
        self.save()
        
    def save(self):
        # mark the session as "modified" to make sure it gets saved
        self.session.modified = True

    # Remove product from the cart
    def remove_product(self, product):
        """
        Remove a product from the cart.
        """
        product_id = str(product.id)
        if product_id in self.cart['products']:
            del self.cart['products'][product_id]
            self.save()

    # Remove service from the cart
    def remove_service(self, service):
        """
        Remove a service from the cart.
        """
        service_id = str(service.id)
        if service_id in self.cart['services']:
            del self.cart['services'][service_id]
            self.save()

    def __iter__(self):
        """
        Iterate over the items in the cart and get the products
        from the database.
        """
        products_ids = self.cart['products'].keys()
        services_ids = self.cart['services'].keys()
        # get the product objects and add them to the cart
        products = Product.objects.filter(id__in=products_ids)
        services = Service.objects.filter(id__in=services_ids)
        cart = self.cart.copy()
        for product in products:
            cart['products'][str(product.id)]['product'] = product
        for service in services:
            cart['services'][str(service.id)]['service'] = service
        for key in cart.keys():
            for item in cart[key].values():
                item['price'] = Decimal(item['price'])
                item['total_price'] = item['price'] * item['quantity']
                yield item
        

    def __len__(self):
        """
        Count all items in the cart.
        """
        if 'products' in self.cart and not 'services' in self.cart:
            return sum(item['quantity'] for item in self.cart['products'].values())
        if 'services' in self.cart and not 'products' in self.cart:
            return sum(item['quantity'] for item in self.cart['services'].values())
        if 'products' in self.cart and 'services' in self.cart:
            return sum(item['quantity'] for item in self.cart['products'].values()) + sum(item['quantity'] for item in self.cart['services'].values())
    
    def get_total_price_products(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart['products'].values())
    
    def get_total_price_services(self):
        return sum(Decimal(item['price']) * item['quantity'] for item in self.cart['services'].values())

    def get_total_price(self):
        return self.get_total_price_products() + self.get_total_price_services()

    def clear(self):
        # remove cart from session
        del self.session[settings.CART_SESSION_ID]
        self.save()