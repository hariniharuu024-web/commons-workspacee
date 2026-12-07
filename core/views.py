from django.shortcuts import render
from django.utils import timezone

from cabins.models import Cabin, CabinBooking, Desk, DeskBooking
from cafeteria.models import MenuItem, Order
from itsupport.models import InternetPlan, PlanSubscription, SupportTicket
from rooms.models import ConferenceRoom, RoomBooking


def home(request):
    context = {
        "cabin_count": Cabin.objects.filter(is_active=True).count(),
        "desk_count": Desk.objects.filter(is_active=True).count(),
        "room_count": ConferenceRoom.objects.filter(is_active=True).count(),
        "plan_count": InternetPlan.objects.filter(is_active=True).count(),
        "menu_count": MenuItem.objects.filter(is_available=True).count(),
    }
    if request.user.is_authenticated:
        today = timezone.localdate()
        user = request.user
        context.update(
            {
                "cabin_bookings": CabinBooking.objects.filter(
                    user=user, status="active", end_date__gte=today
                ).select_related("cabin")[:5],
                "desk_bookings": DeskBooking.objects.filter(
                    user=user, status="active", date__gte=today
                ).select_related("desk").order_by("date")[:5],
                "room_bookings": RoomBooking.objects.filter(
                    user=user, status="active", date__gte=today
                ).select_related("room").order_by("date", "start_time")[:5],
                "open_tickets": SupportTicket.objects.filter(user=user).exclude(
                    status__in=["resolved", "closed"]
                )[:5],
                "recent_orders": Order.objects.filter(user=user)[:5],
                "current_plan": PlanSubscription.objects.filter(user=user, status="active")
                .select_related("plan")
                .first(),
            }
        )
    return render(request, "core/home.html", context)
