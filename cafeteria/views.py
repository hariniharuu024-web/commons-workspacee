from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import MenuItem, Order, OrderItem


@login_required
def menu(request):
    items = list(MenuItem.objects.filter(is_available=True))

    if request.method == "POST":
        location = request.POST.get("delivery_location", "").strip()
        notes = request.POST.get("notes", "").strip()
        chosen = []
        for item in items:
            raw = request.POST.get(f"qty_{item.id}", "0")
            try:
                qty = int(raw)
            except ValueError:
                qty = 0
            if qty > 0:
                chosen.append((item, min(qty, 20)))

        if not chosen:
            messages.error(request, "Please select at least one item.")
        elif not location:
            messages.error(request, "Please tell us where to deliver your order.")
        else:
            with transaction.atomic():
                order = Order.objects.create(user=request.user, delivery_location=location, notes=notes)
                for item, qty in chosen:
                    OrderItem.objects.create(order=order, menu_item=item, quantity=qty, unit_price=item.price)
            messages.success(request, f"Order #{order.pk} has been placed.")
            return redirect("cafeteria:orders")

    grouped = []
    for key, label in MenuItem.CATEGORIES:
        group = [i for i in items if i.category == key]
        if group:
            grouped.append((label, group))
    return render(request, "cafeteria/menu.html", {"grouped": grouped})


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).prefetch_related("items__menu_item")
    return render(request, "cafeteria/order_list.html", {"orders": orders})


@login_required
@require_POST
def cancel_order(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    if order.status == "placed":
        order.status = "cancelled"
        order.save()
        messages.success(request, f"Order #{order.pk} has been cancelled.")
    else:
        messages.error(request, "This order is already being prepared and can no longer be cancelled.")
    return redirect("cafeteria:orders")
