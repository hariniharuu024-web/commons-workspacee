from django.conf import settings
from django.db import models


class InternetPlan(models.Model):
    name = models.CharField(max_length=60, unique=True)
    speed_mbps = models.PositiveIntegerField(help_text="Speed in Mbps")
    monthly_price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.CharField(max_length=200, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["speed_mbps"]

    def __str__(self):
        return f"{self.name} ({self.speed_mbps} Mbps)"


class PlanSubscription(models.Model):
    STATUS = [("active", "Active"), ("cancelled", "Cancelled")]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="plan_subscriptions")
    plan = models.ForeignKey(InternetPlan, on_delete=models.PROTECT, related_name="subscriptions")
    start_date = models.DateField(auto_now_add=True)
    status = models.CharField(max_length=12, choices=STATUS, default="active")

    class Meta:
        ordering = ["-start_date", "-id"]

    def __str__(self):
        return f"{self.user} - {self.plan.name}"


class SupportTicket(models.Model):
    CATEGORIES = [
        ("internet", "Internet or Wi-Fi"),
        ("network", "LAN or Network Port"),
        ("hardware", "Hardware"),
        ("software", "Software or Access"),
        ("other", "Other"),
    ]
    PRIORITIES = [("low", "Low"), ("medium", "Medium"), ("high", "High")]
    STATUS = [
        ("open", "Open"),
        ("in_progress", "In Progress"),
        ("resolved", "Resolved"),
        ("closed", "Closed"),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="support_tickets")
    category = models.CharField(max_length=15, choices=CATEGORIES, default="internet")
    subject = models.CharField(max_length=120)
    description = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITIES, default="medium")
    status = models.CharField(max_length=15, choices=STATUS, default="open")
    staff_response = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"#{self.pk} {self.subject}"
