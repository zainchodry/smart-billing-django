from django.shortcuts import render, get_object_or_404, redirect
from . models import *
from . forms import *
from django.contrib import messages



def customer_list(request):
    customers = Customer.objects.all()
    return render(request, "customer_list.html",{"customers":customers})


def customer_create(request):
    if request.method == 'POST':
        form = CustomerForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Customer Will Create Successfuly")
            return redirect("customers:customer_list")
    else:
        form = CustomerForm()
    return render(request, "customer_form.html", {"form":form})



def customer_update(request, pk):
    customer = get_object_or_404(Customer,pk = pk)
    if request.method == 'POST':
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            messages.success(request, "Form Were Updated Successfully")
            return redirect("customers:customer_list")
        
    form = CustomerForm(instance=customer)
    context = {
        "form":form
    }
    return render(request, "customer_form.html", context)




def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, "Customer Were Deletd Successfully")
        return redirect("customers:customer_list")
    return render(request,"customer_confirm_delete.html")



