from django.shortcuts import render
from customers.models import Customer
from products.models import Product
from sales.models import Invoice
from django.contrib.auth.decorators import login_required



@login_required
def dashboard_view(request):
    total_customers = Customer.objects.count()
    total_products = Product.objects.count()
    total_invoices = Invoice.objects.count()
    total_sales_amount = sum(invoice.total_amount for invoice in Invoice.objects.all())
    
    # Low stock products
    low_stock_products = Product.objects.filter(quantity__lte=5)

    context = {
        "total_customers": total_customers,
        "total_products": total_products,
        "total_invoices": total_invoices,
        "total_sales_amount": total_sales_amount,
        "low_stock_products": low_stock_products,
    }
    return render(request, "dashboard.html", context)
