from django.shortcuts import render

# Create your views here.
def store_list(request):
    return render(request, 'stores/list.html')

# def store_detail(request, store_id):
#     return render(request, 'stores/store_detail.html', {'store_id': store_id})

# def store_create(request):
#     return render(request, 'stores/store_form.html')

# def store_delete(request):
#     return render(request, 'stores/store_confirm_delete.html')

# def store_update(request):
#     return render(request, 'stores/store_form.html')

# def store_list_products(request, store_id):
#     return render(request, 'stores/products/list.html', {'store_id': store_id})

# def store_add_product(request, store_id):
#     return render(request, 'stores/products/add_product.html', {'store_id': store_id})

# def store_remove_product(request, store_id, product_id):
#     return render(request, 'stores/products/remove_product.html', {'store_id': store_id, 'product_id': product_id})

# def store_update_product(request, store_id, product_id):
#     return render(request, 'stores/products/update_product.html', {'store_id': store_id, 'product_id': product_id})