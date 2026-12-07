from django.contrib import admin

from .models import Cabin, CabinBooking, Desk, DeskBooking


@admin.register(Cabin)
class CabinAdmin(admin.ModelAdmin):
    list_display = ("name", "floor", "capacity", "monthly_rent", "is_active")
    list_filter = ("floor", "is_active")
    search_fields = ("name",)


@admin.register(CabinBooking)
class CabinBookingAdmin(admin.ModelAdmin):
    list_display = ("cabin", "user", "start_date", "end_date", "status")
    list_filter = ("status", "cabin")
    search_fields = ("user__username", "cabin__name")


@admin.register(Desk)
class DeskAdmin(admin.ModelAdmin):
    list_display = ("code", "zone", "daily_rate", "is_active")
    list_filter = ("zone", "is_active")
    search_fields = ("code",)


@admin.register(DeskBooking)
class DeskBookingAdmin(admin.ModelAdmin):
    list_display = ("desk", "user", "date", "status")
    list_filter = ("status", "date")
    search_fields = ("user__username", "desk__code")
