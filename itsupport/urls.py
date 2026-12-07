from django.urls import path

from . import views

app_name = "itsupport"

urlpatterns = [
    path("", views.plan_list, name="plans"),
    path("subscribe/<int:pk>/", views.subscribe, name="subscribe"),
    path("unsubscribe/", views.cancel_subscription, name="unsubscribe"),
    path("tickets/", views.ticket_list, name="tickets"),
    path("tickets/new/", views.ticket_create, name="ticket_create"),
    path("tickets/<int:pk>/", views.ticket_detail, name="ticket_detail"),
]
