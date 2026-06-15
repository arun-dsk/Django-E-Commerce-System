from django.shortcuts import render,redirect
from .models import Product,Category
from django.db.models import Q
import json

# Create your views here.


def home(req):
    return render(req,'Home.html')

def product(req):
    products=Product.objects.all()
    categorys=Category.objects.all()

    category_id=req.GET.get("category")
    sort=req.GET.get("sort")

    if category_id:
        products=products.filter(category=category_id)

    if sort:
        if sort=="low":
            products=products.order_by("price")
        elif sort=="high":
            products=products.order_by("-price")

    content={
        "products":products,
        "categories":categorys
    }

    return render(req,"product.html",content)


def cart(req):
    cart = req.COOKIES.get('cart')

    if cart:
        cart = json.loads(cart)
    else:
        cart = {}

    products = []
    total = 0

    for product_id, qty in cart.items():
        product = Product.objects.get(id=product_id)
        product.qty = qty
        product.subtotal = product.price * qty
        total += product.subtotal
        products.append(product)

    return render(req, 'cart.html', {
        'products': products,
        'total': total
    })


def add_to_cart(req,product_id):
    cart = req.COOKIES.get('cart')

    if cart:
        cart = json.loads(cart)
    else:
        cart = {}

    if str(product_id) in cart:
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] = 1

    response = redirect('product')

    response.set_cookie('cart', json.dumps(cart))

    return response

def remove_from_cart(req, product_id):
    cart = req.COOKIES.get('cart')

    if cart:
        cart = json.loads(cart)
    else:
        cart = {}

    product_id = str(product_id)

    if product_id in cart:
        if cart[product_id] > 1:
            cart[product_id] -= 1
        else:
            cart.pop(product_id)

    response = redirect('cart')


    if cart:
        response.set_cookie('cart', json.dumps(cart))
    else:
        response.delete_cookie('cart')

    return response



def search(request):
    query = request.GET.get('q')
    products = []

    if query:
        products = Product.objects.filter(
            Q(name__icontains=query) |
            Q(desc__icontains=query) |
            Q(manu__icontains=query)
        )

    return render(request, 'search.html', {
        'products': products,
        'query': query
    })

