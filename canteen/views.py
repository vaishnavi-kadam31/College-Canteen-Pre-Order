from django.shortcuts import render, redirect
from django.contrib import messages
from .models import FoodItem, FoodOrder
from .forms import FoodOrderForm

def home(request):
    foods = FoodItem.objects.filter(is_available=True).order_by("name")
    return render(request, "canteen/home.html", {"foods": foods})

def place_order(request):
    if request.method == "POST":
        form = FoodOrderForm(request.POST)
        if form.is_valid():
            order = form.save()
            messages.success(request, f"Your order #{order.id} has been placed successfully.")
            return redirect("order_success", order_id=order.id)
    else:
        form = FoodOrderForm()
    return render(request, "canteen/order.html", {"form": form})

def order_success(request, order_id):
    order = FoodOrder.objects.select_related("food_item").get(id=order_id)
    return render(request, "canteen/success.html", {"order": order})
