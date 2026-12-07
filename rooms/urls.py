from django.urls import path

from . import views

app_name = "rooms"

urlpatterns = [
    path("", views.room_list, name="list"),
    path("book/", views.book_room, name="book"),
    path("my-bookings/", views.my_bookings, name="my_bookings"),
    path("cancel/<int:pk>/", views.cancel_booking, name="cancel"),
]
