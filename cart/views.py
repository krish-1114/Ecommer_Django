from django.shortcuts import render, redirect, get_object_or_404
from products.models import products as Product


# ADD TO CART

def add_to_cart(req, id):
    
    product = get_object_or_404(Product, id=id)

    cart = req.session.get('cart', {})

    product_id = str(product.id)

    # Increase quantity if already exists

    if product_id in cart:
        cart[product_id] += 1

    else:
        cart[product_id] = 1

    req.session['cart'] = cart

    return redirect('cart_view')


# CART PAGE

def cart_view(req):
    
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

    return render(req, 'Cart.html', {
        'cart_items': cart_items,
        'total': total
    })


# INCREASE QUANTITY

def increase_quantity(req, id):

    cart = req.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:
        cart[product_id] += 1

    req.session['cart'] = cart

    return redirect('cart_view')


# DECREASE QUANTITY

def decrease_quantity(req, id):

    cart = req.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:

        cart[product_id] -= 1

        # Remove if quantity becomes 0

        if cart[product_id] <= 0:
            del cart[product_id]

    req.session['cart'] = cart

    return redirect('cart_view')


# REMOVE ITEM

def remove_item(req, id):

    cart = req.session.get('cart', {})

    product_id = str(id)

    if product_id in cart:
        del cart[product_id]

    req.session['cart'] = cart

    return redirect('cart_view')