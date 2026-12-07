from django.contrib import admin

from .models import ConferenceRoom, RoomBooking


@admin.register(ConferenceRoom)
class ConferenceRoomAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity", "hourly_rate", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name",)


@admin.register(RoomBooking)
class RoomBookingAdmin(admin.ModelAdmin):
    list_display = ("room", "user", "date", "start_time", "end_time", "attendees", "status")
    list_filter = ("status", "room", "date")
    search_fields = ("user__username", "purpose")
