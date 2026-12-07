from django import forms

from .models import ConferenceRoom, RoomBooking


class RoomBookingForm(forms.ModelForm):
    class Meta:
        model = RoomBooking
        fields = ["room", "date", "start_time", "end_time", "attendees", "purpose"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "start_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
            "end_time": forms.TimeInput(attrs={"type": "time"}, format="%H:%M"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["room"].queryset = ConferenceRoom.objects.filter(is_active=True)
