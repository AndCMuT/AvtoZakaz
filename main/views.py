from django.shortcuts import render, redirect
from .models import Order, Car
from .forms import RegisterForm, OrderForm
from django.contrib.auth.decorators import login_required

def index(request):
    return render(request, "index.html")

def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(index)

    else:
        form = RegisterForm()

    return render(request, 'register.html', {"form": form})

@login_required
def cabinet(request):

    orders = Order.objects.filter(user=request.user)

    return render(request, "cabinet.html", {"orders": orders})

@login_required
def rent_car(request):
    if request.method == "POST":
        form = OrderForm(request.POST)

        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()

            return redirect("cabinet")
    else:
        form = OrderForm()

    return render(request, "rent_car.html", {"form": form})
