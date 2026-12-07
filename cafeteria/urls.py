from django.urls import path

from . import views

app_name = "cafeteria"

urlpatterns = [
    path("", views.menu, name="menu"),
    path("orders/", views.order_list, name="orders"),
    path("orders/<int:pk>/cancel/", views.cancel_order, name="cancel"),
]
