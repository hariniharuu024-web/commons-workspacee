from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import CabinBookingForm
from .models import Cabin, CabinBooking, Desk, DeskBooking


@login_required
def cabin_list(request):
    today = timezone.localdate()
    occupied_ids = set(
        CabinBooking.objects.filter(
            status="active", start_date__lte=today, end_date__gte=today
        ).values_list("cabin_id", flat=True)
    )
    cabins = list(Cabin.objects.filter(is_active=True))
    for cabin in cabins:
        cabin.occupied = cabin.id in occupied_ids
    return render(request, "cabins/cabin_list.html", {"cabins": cabins})


@login_required
def book_cabin(request):
    initial = {}
    if request.GET.get("cabin"):
        initial["cabin"] = request.GET.get("cabin")
    form = CabinBookingForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.save()
        messages.success(request, f"{booking.cabin.name} has been booked from {booking.start_date} to {booking.end_date}.")
        return redirect("cabins:my_bookings")
    return render(request, "cabins/cabin_form.html", {"form": form})


@login_required
def desk_list(request):
    today = timezone.localdate()
    try:
        day = date.fromisoformat(request.GET.get("date", ""))
    except ValueError:
        day = today
    if day < today:
        day = today

    bookings = DeskBooking.objects.filter(date=day, status="active")
    booked_ids = set(bookings.values_list("desk_id", flat=True))
    mine_ids = set(bookings.filter(user=request.user).values_list("desk_id", flat=True))

    desks = list(Desk.objects.filter(is_active=True))
    for desk in desks:
        desk.booked = desk.id in booked_ids
        desk.mine = desk.id in mine_ids
    available = sum(1 for d in desks if not d.booked)
    return render(
        request,
        "cabins/desk_list.html",
        {"desks": desks, "day": day, "today": today, "available": available, "total": len(desks)},
    )


@login_required
@require_POST
def book_desk(request):
    desk = get_object_or_404(Desk, pk=request.POST.get("desk"), is_active=True)
    try:
        day = date.fromisoformat(request.POST.get("date", ""))
    except ValueError:
        messages.error(request, "Please choose a valid date.")
        return redirect("cabins:desks")

    if day < timezone.localdate():
        messages.error(request, "You cannot book a desk for a past date.")
    elif DeskBooking.objects.filter(desk=desk, date=day, status="active").exists():
        messages.error(request, "That desk has just been taken. Please pick another.")
    elif DeskBooking.objects.filter(user=request.user, date=day, status="active").exists():
        messages.error(request, "You already have a desk booked for that date.")
    else:
        DeskBooking.objects.create(user=request.user, desk=desk, date=day)
        messages.success(request, f"Desk {desk.code} is reserved for {day}.")
        return redirect("cabins:my_bookings")
    return redirect(f"/cabins/desks/?date={day.isoformat()}")


@login_required
def my_bookings(request):
    cabin_bookings = CabinBooking.objects.filter(user=request.user).select_related("cabin")
    desk_bookings = DeskBooking.objects.filter(user=request.user).select_related("desk")
    return render(
        request,
        "cabins/my_bookings.html",
        {
            "cabin_bookings": cabin_bookings,
            "desk_bookings": desk_bookings,
            "today": timezone.localdate(),
        },
    )


@login_required
@require_POST
def cancel_cabin_booking(request, pk):
    booking = get_object_or_404(CabinBooking, pk=pk, user=request.user)
    booking.status = "cancelled"
    booking.save()
    messages.success(request, "Cabin booking cancelled.")
    return redirect("cabins:my_bookings")


@login_required
@require_POST
def cancel_desk_booking(request, pk):
    booking = get_object_or_404(DeskBooking, pk=pk, user=request.user)
    booking.status = "cancelled"
    booking.save()
    messages.success(request, "Desk booking cancelled.")
    return redirect("cabins:my_bookings")
