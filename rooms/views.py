from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import RoomBookingForm
from .models import ConferenceRoom, RoomBooking


@login_required
def room_list(request):
    today = timezone.localdate()
    try:
        day = date.fromisoformat(request.GET.get("date", ""))
    except ValueError:
        day = today
    if day < today:
        day = today

    bookings = RoomBooking.objects.filter(date=day, status="active").order_by("start_time")
    rooms = list(ConferenceRoom.objects.filter(is_active=True))
    for room in rooms:
        room.slots = [b for b in bookings if b.room_id == room.id]
    return render(request, "rooms/room_list.html", {"rooms": rooms, "day": day, "today": today})


@login_required
def book_room(request):
    initial = {}
    for key in ("room", "date"):
        if request.GET.get(key):
            initial[key] = request.GET.get(key)
    form = RoomBookingForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        booking = form.save(commit=False)
        booking.user = request.user
        booking.save()
        messages.success(request, f"{booking.room.name} is reserved on {booking.date}.")
        return redirect("rooms:my_bookings")
    return render(request, "rooms/room_form.html", {"form": form})


@login_required
def my_bookings(request):
    bookings = RoomBooking.objects.filter(user=request.user).select_related("room")
    return render(request, "rooms/my_bookings.html", {"bookings": bookings, "today": timezone.localdate()})


@login_required
@require_POST
def cancel_booking(request, pk):
    booking = get_object_or_404(RoomBooking, pk=pk, user=request.user)
    booking.status = "cancelled"
    booking.save()
    messages.success(request, "Room booking cancelled.")
    return redirect("rooms:my_bookings")
