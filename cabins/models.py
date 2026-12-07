import math

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import Q
from django.utils import timezone

STATUS_CHOICES = [("active", "Active"), ("cancelled", "Cancelled")]


class Cabin(models.Model):
    """A private cabin that can be rented for a period of time."""

    name = models.CharField(max_length=60, unique=True)
    floor = models.PositiveSmallIntegerField(default=1)
    capacity = models.PositiveSmallIntegerField(help_text="Number of seats in the cabin")
    monthly_rent = models.DecimalField(max_digits=9, decimal_places=2)
    amenities = models.CharField(max_length=200, blank=True, help_text="Separate items with commas")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["floor", "name"]

    def __str__(self):
        return self.name

    @property
    def amenity_list(self):
        return [a.strip() for a in self.amenities.split(",") if a.strip()]


class CabinBooking(models.Model):
    """A member's booking of a cabin between two dates."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="cabin_bookings")
    cabin = models.ForeignKey(Cabin, on_delete=models.CASCADE, related_name="bookings")
    start_date = models.DateField()
    end_date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.cabin} ({self.start_date} to {self.end_date})"

    @property
    def estimated_cost(self):
        days = (self.end_date - self.start_date).days + 1
        months = max(1, math.ceil(days / 30))
        return self.cabin.monthly_rent * months

    def clean(self):
        if self.start_date and self.end_date:
            if self.end_date < self.start_date:
                raise ValidationError("End date cannot be earlier than the start date.")
            if self._state.adding and self.start_date < timezone.localdate():
                raise ValidationError("Start date cannot be in the past.")
        if self.cabin_id and self.start_date and self.end_date and self.status == "active":
            clash = CabinBooking.objects.filter(
                cabin_id=self.cabin_id,
                status="active",
                start_date__lte=self.end_date,
                end_date__gte=self.start_date,
            ).exclude(pk=self.pk)
            if clash.exists():
                raise ValidationError("This cabin is already booked for part of the selected period.")
            image = models.ImageField(
    upload_to="workspace/cabins/",
    blank=True,
    null=True
)


class Desk(models.Model):
    """A hot-desk that can be reserved for a single day."""

    ZONES = [
        ("open", "Open Floor"),
        ("window", "Window Side"),
        ("quiet", "Quiet Zone"),
    ]

    code = models.CharField(max_length=10, unique=True)
    zone = models.CharField(max_length=10, choices=ZONES, default="open")
    daily_rate = models.DecimalField(max_digits=7, decimal_places=2)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["code"]

    def __str__(self):
        return f"{self.code} ({self.get_zone_display()})"


class DeskBooking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="desk_bookings")
    desk = models.ForeignKey(Desk, on_delete=models.CASCADE, related_name="bookings")
    date = models.DateField()
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(upload_to="workspace/desks/", blank=True, null=True)

    class Meta:
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(
                fields=["desk", "date"],
                condition=Q(status="active"),
                name="unique_active_desk_booking",
            )
        ]
        

    def __str__(self):
        return f"{self.desk.code} on {self.date}"
