from django.conf import settings
from django.db import models


class Profile(models.Model):
    """Extra member details attached to Django's built-in User."""

    MEMBER_TYPES = [
        ("hot_desk", "Hot-Desk Member"),
        ("cabin", "Cabin Member"),
        ("day_pass", "Day Pass"),
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="profile"
    )
    phone = models.CharField(max_length=15, blank=True)
    company = models.CharField(max_length=100, blank=True)
    member_type = models.CharField(max_length=20, choices=MEMBER_TYPES, default="hot_desk")
    joined_on = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username
