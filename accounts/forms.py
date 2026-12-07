from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Profile


class RegisterForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, label="First name")
    last_name = forms.CharField(max_length=50, required=False, label="Last name")
    email = forms.EmailField(label="Email address")
    phone = forms.CharField(max_length=15, required=False, label="Phone number")
    company = forms.CharField(max_length=100, required=False, label="Company or organisation")
    member_type = forms.ChoiceField(choices=Profile.MEMBER_TYPES, label="Membership type")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "last_name", "email")

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data["first_name"]
        user.last_name = self.cleaned_data["last_name"]
        user.email = self.cleaned_data["email"]
        user.save()
        Profile.objects.create(
            user=user,
            phone=self.cleaned_data["phone"],
            company=self.cleaned_data["company"],
            member_type=self.cleaned_data["member_type"],
        )
        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["phone", "company", "member_type"]
        labels = {
            "phone": "Phone number",
            "company": "Company or organisation",
            "member_type": "Membership type",
        }
