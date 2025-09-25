from django.shortcuts import render

# Create your views here.
def cart_add(request, store_product_id):
    # Logic to add a product to the cart
    pass

def cart_remove(request, item_id):
    # Logic to remove a product from the cart
    pass

def cart_detail(request):
    # Logic to display the cart details
    return render(request, 'cart/cart.html')