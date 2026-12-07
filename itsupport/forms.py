from django import forms

from .models import SupportTicket


class TicketForm(forms.ModelForm):
    class Meta:
        model = SupportTicket
        fields = ["category", "subject", "description", "priority"]
        widgets = {"description": forms.Textarea(attrs={"rows": 5})}
