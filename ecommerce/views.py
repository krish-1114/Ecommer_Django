from django.shortcuts import render, redirect, get_object_or_404
from products.models import products as Product

def login(req):
    return render(req,'users/Login.html')

def add_to_cart(req, id):

    product = get_object_or_404(Product, id=id)

    cart = req.session.get('cart', [])

    if product.id not in cart:
        cart.append(product.id)

    req.session['cart'] = cart

    return redirect('product_view')


def cart_view(req):

    cart = req.session.get('cart', [])

    products = Product.objects.filter(id__in=cart)

    total = sum(product.price for product in products)

    return render(req, 'Cart.html', {
        'products': products,
        'total': total
    })
    

def home_view(req):

    if not req.session.get('user_id'):
        return redirect('login')

    # Get latest 4 products

    featured_products = Product.objects.all()[:4]

    return render(req, 'Home.html', {
        'featured_products': featured_products
    })


def logout_view(req):

    req.session.flush()

    return redirect('login')
