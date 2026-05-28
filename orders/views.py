from django.shortcuts import render

# Create your views here.
# chechout order history 

from django.shortcuts import render, redirect
from products.models import products as Product
from users.models import Datas


def checkout_view(req):

    # Check login

    user_id = req.session.get('user_id')

    if not user_id:
        return redirect('login')

    # Get current user

    user = Datas.objects.get(id=user_id)

    # Get cart

    cart = req.session.get('cart', {})

    cart_items = []

    total = 0

    for product_id, quantity in cart.items():

        product = Product.objects.get(id=product_id)

        subtotal = product.price * quantity

        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(req, 'checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'user': user
    })