from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category
from .forms import ProductForm, CategoryForm

# ---------- CATEGORY ----------
def category_list(request):
    categories = Category.objects.all()
    return render(request, "category_list.html", {"categories": categories})



def category_create(request):
    if request.method == "POST":
        form = CategoryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("products:category_list")
    else:
        form = CategoryForm()
    return render(request, "category_form.html", {"form": form})



def category_update(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        form = CategoryForm(request.POST, instance=category)
        if form.is_valid():
            form.save()
            return redirect("products:category_list")
    else:
        form = CategoryForm(instance=category)
    return render(request, "category_form.html", {"form": form})



def category_delete(request, pk):
    category = get_object_or_404(Category, pk=pk)
    if request.method == "POST":
        category.delete()
        return redirect("products:category_list")
    return render(request, "category_confirm_delete.html", {"category": category})



def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})



def product_create(request):
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("products:product_list")
    else:
        form = ProductForm()
    return render(request, "product_form.html", {"form": form})



def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("products:product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "product_form.html", {"form": form})



def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == "POST":
        product.delete()
        return redirect("products:product_list")
    return render(request, "product_confirm_delete.html", {"product": product})
