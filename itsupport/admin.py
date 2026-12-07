from django.contrib import admin

from .models import InternetPlan, PlanSubscription, SupportTicket


@admin.register(InternetPlan)
class InternetPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "speed_mbps", "monthly_price", "is_active")
    list_filter = ("is_active",)


@admin.register(PlanSubscription)
class PlanSubscriptionAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "start_date", "status")
    list_filter = ("status", "plan")
    search_fields = ("user__username",)


@admin.register(SupportTicket)
class SupportTicketAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "user", "category", "priority", "status", "created_at")
    list_filter = ("status", "priority", "category")
    search_fields = ("subject", "user__username")
    readonly_fields = ("created_at", "updated_at")
