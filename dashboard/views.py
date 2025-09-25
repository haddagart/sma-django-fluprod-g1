from django.shortcuts import render

# Create your views here.
def vendor_dashboard(request):
    # Logic for vendor dashboard
    return render(request, 'dashboard/vendor.html')

def client_dashboard(request):
    # Logic for client dashboard
    return render(request, 'dashboard/client.html')

def admin_dashboard(request):
    # Logic for admin dashboard
    return render(request, 'dashboard/admin.html')