from django.shortcuts import render

# Create your views here.
def product_list(request):
    # Logic to retrieve and display a list of products
    return render(request, 'catalog/product_list.html')

def product_detail(request, product_id):
    # Logic to retrieve and display details of a specific product
    return render(request, 'catalog/product_detail.html', {'product_id': product_id})

def product_by_category(request, category):
    # Logic to retrieve and display products by category
    return render(request, 'catalog/product_by_category.html', {'category': category})

def search_products(request):
    # Logic to search for products based on a query parameter
    query = request.GET.get('q', '')
    return render(request, 'catalog/search_results.html', {'query': query})