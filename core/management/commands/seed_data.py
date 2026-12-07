
from django.core.management.base import BaseCommand
from django.db import transaction

from cabins.models import Desk, Cabin
from rooms.models import ConferenceRoom
from itsupport.models import InternetPlan
from cafeteria.models import MenuItem


class Command(BaseCommand):
    help = "Automatically add sample data to Commons Workspace"

    @transaction.atomic
    def handle(self, *args, **options):

        # 1. HOT DESKS
        desks = [
            ("D-01", "open", "150"),
            ("D-02", "open", "150"),
            ("D-03", "open", "150"),
            ("D-04", "open", "150"),
            ("D-05", "window", "200"),
            ("D-06", "window", "200"),
            ("D-07", "window", "200"),
            ("D-08", "window", "200"),
            ("D-09", "quiet", "180"),
            ("D-10", "quiet", "180"),
            ("D-11", "quiet", "180"),
            ("D-12", "quiet", "180"),
        ]

        for code, zone, rate in desks:
            Desk.objects.update_or_create(
                code=code,
                defaults={
                    "zone": zone,
                    "daily_rate": rate,
                    "is_active": True,
                },
            )

        # 2. PRIVATE CABINS
        cabins = [
            ("Cabin A", 1, 4, "12000", "Wi-Fi, AC, Chairs"),
            ("Cabin B", 1, 6, "16000", "Wi-Fi, AC, Whiteboard"),
            ("Cabin C", 2, 8, "22000", "Wi-Fi, AC, Projector"),
            ("Cabin D", 2, 10, "28000", "Wi-Fi, AC, Meeting Table"),
        ]

        for name, floor, capacity, rent, amenities in cabins:
            Cabin.objects.update_or_create(
                name=name,
                defaults={
                    "floor": floor,
                    "capacity": capacity,
                    "monthly_rent": rent,
                    "amenities": amenities,
                    "is_active": True,
                },
            )

        # 3. CONFERENCE ROOMS
        rooms = [
            ("Meeting Room 1", 6, "400", "Projector, Wi-Fi, AC"),
            ("Meeting Room 2", 10, "600", "Smart TV, Wi-Fi, AC"),
            ("Conference Hall", 20, "1000", "Projector, Sound System, Wi-Fi"),
        ]

        for name, capacity, rate, amenities in rooms:
            ConferenceRoom.objects.update_or_create(
                name=name,
                defaults={
                    "capacity": capacity,
                    "hourly_rate": rate,
                    "amenities": amenities,
                    "is_active": True,
                },
            )

        # 4. INTERNET PLANS
        plans = [
            ("Basic Plan", 50, "499", "50 Mbps high-speed internet"),
            ("Standard Plan", 100, "799", "100 Mbps high-speed internet"),
            ("Premium Plan", 200, "1299", "200 Mbps high-speed internet"),
        ]

        for name, speed, price, description in plans:
            InternetPlan.objects.update_or_create(
                name=name,
                defaults={
                    "speed_mbps": speed,
                    "monthly_price": price,
                    "description": description,
                    "is_active": True,
                },
            )

        # 5. CAFETERIA MENU
        menu_items = [
            ("Tea", "beverages", "Fresh hot tea", "15"),
            ("Coffee", "beverages", "Fresh filter coffee", "25"),
            ("Cold Coffee", "beverages", "Chilled coffee", "60"),
            ("Fresh Juice", "beverages", "Seasonal fruit juice", "50"),
            ("Veg Sandwich", "snacks", "Fresh vegetable sandwich", "60"),
            ("Samosa", "snacks", "Crispy potato samosa", "20"),
            ("French Fries", "snacks", "Crispy salted fries", "80"),
            ("Veg Burger", "snacks", "Vegetable burger", "90"),
            ("Veg Meals", "meals", "Complete vegetarian meal", "120"),
            ("Paneer Biryani", "meals", "Spiced paneer biryani", "150"),
            ("Chocolate Cake", "desserts", "Chocolate slice", "70"),
            ("Ice Cream", "desserts", "Vanilla ice cream", "50"),
        ]

        for name, category, description, price in menu_items:
            MenuItem.objects.update_or_create(
                name=name,
                defaults={
                    "category": category,
                    "description": description,
                    "price": price,
                    "is_available": True,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "SUCCESS! Commons Workspace sample data created/updated.\n"
                "12 Desks | 4 Cabins | 3 Conference Rooms\n"
                "3 Internet Plans | 12 Cafeteria Items"
            )
        )

