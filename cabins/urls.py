from django.urls import path

from . import views

app_name = "cabins"

urlpatterns = [
    path("", views.cabin_list, name="list"),
    path("book/", views.book_cabin, name="book"),
    path("desks/", views.desk_list, name="desks"),
    path("desks/book/", views.book_desk, name="book_desk"),
    path("my-bookings/", views.my_bookings, name="my_bookings"),
    path("cancel-cabin/<int:pk>/", views.cancel_cabin_booking, name="cancel_cabin"),
    path("cancel-desk/<int:pk>/", views.cancel_desk_booking, name="cancel_desk"),
]
