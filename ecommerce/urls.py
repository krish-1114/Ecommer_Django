from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [

    path('admin/', admin.site.urls),

    path('', views.home_view, name='home'),

    path('', include('users.urls')),

    path('products/', include('products.urls')),

    path('cart/', include('cart.urls')),

    path('orders/', include('orders.urls')),

    path('logout/', views.logout_view, name='logout'),

]