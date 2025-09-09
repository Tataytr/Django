from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from . models import Product,Cart,CartItem

import json


# Create your views here.
def store(request):

    products = Product.objects.all()

    
    context = {

    "products": products
    }
    return render(request, 'ecomm/store.html', context)




def updateCart(request):
    data = json.loads(request.body)
    product_id = data['product_id']
    product = Product.objects.get(id=product_id)

    if request.user.is_authenticated:
        # get or create cart
        cart, created = Cart.objects.get_or_create(user=request.user, complete=False)

        # get or create cart item
        cartitem, created = CartItem.objects.get_or_create(cart=cart, product=product)

        # increment quantity
        cartitem.quantity += 1
        cartitem.save()

    return JsonResponse({
        "message": "Its working",
        "status": "success"
    })
def cart(request):

    return render(request,)


def signup(request):

    return render(request, 'ecomm/signup.html')


def login(request):

    return render(request, 'ecomm/login.html')


def cart(request):

    return render(request, 'ecomm/cart.html')




    