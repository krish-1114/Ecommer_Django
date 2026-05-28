from django.shortcuts import render
from .models import products as Product


def product_view(req):

    products = Product.objects.all()

    category = req.GET.get('category')

    if category:
        products = products.filter(category__iexact=category)

    sort = req.GET.get('sort')

    if sort == 'HighToLow':
        products = products.order_by('-price')

    elif sort == 'LowToHigh':
        products = products.order_by('price')

    return render(req, 'product.html', {
        'products': products
    })