from django.shortcuts import render, redirect
from .models import Datas

def register_view(req):

    if req.method == 'POST':

        name = req.POST.get("name")
        email = req.POST.get("email")
        password = req.POST.get('password')
        con_pass = req.POST.get('con_pass')

        # Password Match Check
        if password == con_pass:

            Datas.objects.create(
                name=name,
                email=email,
                password=password
            )

            return redirect('login')

        else:

            return render(req, 'Register.html', {
                'error': 'Passwords do not match'
            })

    return render(req, 'Register.html')

def login_view(req):

    if req.method == 'POST':

        email = req.POST.get('email')
        password = req.POST.get('password')
        remember = req.POST.get('remember')

        user = Datas.objects.filter(
            email=email,
            password=password
        ).first()

        if user:

            req.session['user_id'] = user.id
            req.session['user_email'] = user.email

            # Remember Me Logic
            if remember:
                req.session.set_expiry(1209600)  # 2 weeks

            else:
                req.session.set_expiry(0)  # Browser close

            return redirect('home')

    return render(req, 'Login.html')

def profile_view(req):

    user_id = req.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = Datas.objects.get(id=user_id)

    # SAVE DATA

    if req.method == "POST":

        user.name = req.POST.get('name')

        user.email = req.POST.get('email')

        user.phone = req.POST.get('phone')

        user.address = req.POST.get('address')

        user.city = req.POST.get('city')

        user.state = req.POST.get('state')

        user.pincode = req.POST.get('pincode')

        user.save()

    return render(req, 'Profile.html', {
        'user': user
    })