from django.shortcuts import render, redirect
from . models import *
from . forms import *
from django.contrib import messages
from django.contrib.auth import logout as auth_logout


def Refister(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Accounts Were Created Successfully")
            return redirect("login")
        messages.error(request, "Invalid Form Type")
    form = RegistrationForm()
    return render(request, "register.html", {"form":form})




def logout(request):
    auth_logout(request)
    messages.success(request, "You Logout Successfully")
    return redirect("login")


