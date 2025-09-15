from django.shortcuts import render, redirect, get_object_or_404
from .models import Invoice, InvoiceItem
from .forms import InvoiceForm, InvoiceItemForm

def invoice_list(request):
    invoices = Invoice.objects.all().order_by('-date')
    return render(request, "invoice_list.html", {"invoices": invoices})

def invoice_create(request):
    if request.method == "POST":
        form = InvoiceForm(request.POST)
        if form.is_valid():
            invoice = form.save()
            return redirect("sales:invoice_update", pk=invoice.pk)
    else:
        form = InvoiceForm()
    return render(request, "invoice_form.html", {"form": form})

def invoice_update(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    items = invoice.items.all()

    if request.method == "POST":
        item_form = InvoiceItemForm(request.POST)
        if item_form.is_valid():
            item = item_form.save(commit=False)
            item.invoice = invoice
            item.save()

            # Decrease stock when item is added
            item.product.quantity -= item.quantity
            item.product.save()

            return redirect("sales:invoice_update", pk=invoice.pk)
    else:
        item_form = InvoiceItemForm()

    return render(request, "invoice_update.html", {
        "invoice": invoice,
        "items": items,
        "item_form": item_form
    })

def invoice_delete(request, pk):
    invoice = get_object_or_404(Invoice, pk=pk)
    if request.method == "POST":
        invoice.delete()
        return redirect("sales:invoice_list")
    return render(request, "invoice_confirm_delete.html", {"invoice": invoice})
