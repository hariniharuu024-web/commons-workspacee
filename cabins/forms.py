from django import forms

from .models import Cabin, CabinBooking


class CabinBookingForm(forms.ModelForm):
    class Meta:
        model = CabinBooking
        fields = ["cabin", "start_date", "end_date"]
        widgets = {
            "start_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
            "end_date": forms.DateInput(attrs={"type": "date"}, format="%Y-%m-%d"),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["cabin"].queryset = Cabin.objects.filter(is_active=True)
