from django.contrib import admin

from .models import Profile


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "member_type", "phone", "company", "joined_on")
    list_filter = ("member_type",)
    search_fields = ("user__username", "user__first_name", "user__last_name", "company")
