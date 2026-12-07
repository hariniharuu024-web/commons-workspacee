from datetime import datetime
from decimal import Decimal

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

STATUS_CHOICES = [("active", "Active"), ("cancelled", "Cancelled")]


class ConferenceRoom(models.Model):
    name = models.CharField(max_length=60, unique=True)
    capacity = models.PositiveSmallIntegerField()
    hourly_rate = models.DecimalField(max_digits=8, decimal_places=2)
    amenities = models.CharField(max_length=200, blank=True, help_text="Separate items with commas")
    is_active = models.BooleanField(default=True)
    image = models.ImageField(
    upload_to="workspace/desks/",
    blank=True,
    null=True
)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.name} (up to {self.capacity})"

    @property
    def amenity_list(self):
        return [a.strip() for a in self.amenities.split(",") if a.strip()]


class RoomBooking(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="room_bookings")
    room = models.ForeignKey(ConferenceRoom, on_delete=models.CASCADE, related_name="bookings")
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    attendees = models.PositiveSmallIntegerField(default=1)
    purpose = models.CharField(max_length=150, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="active")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-start_time"]

    def __str__(self):
        return f"{self.room.name} on {self.date} {self.start_time:%H:%M}-{self.end_time:%H:%M}"

    @property
    def total_cost(self):
        start = datetime.combine(self.date, self.start_time)
        end = datetime.combine(self.date, self.end_time)
        minutes = int((end - start).total_seconds() // 60)
        return (self.room.hourly_rate * Decimal(minutes) / Decimal(60)).quantize(Decimal("0.01"))

    def clean(self):
        if self.start_time and self.end_time and self.end_time <= self.start_time:
            raise ValidationError("End time must be later than the start time.")
        if self._state.adding and self.date and self.date < timezone.localdate():
            raise ValidationError("You cannot book a room for a past date.")
        if self.room_id and self.attendees and self.attendees > self.room.capacity:
            raise ValidationError(f"This room seats at most {self.room.capacity} people.")
        if (
            self.room_id
            and self.date
            and self.start_time
            and self.end_time
            and self.status == "active"
        ):
            clash = RoomBooking.objects.filter(
                room_id=self.room_id,
                date=self.date,
                status="active",
                start_time__lt=self.end_time,
                end_time__gt=self.start_time,
            ).exclude(pk=self.pk)
            if clash.exists():
                raise ValidationError("This room is already booked during the selected time.")
