"""Seed sample data for InstantFix development."""
import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "instantfix.settings")
django.setup()

from api.models import Customer, Technician, Booking

# Customers
c1, _ = Customer.objects.get_or_create(
    phone="9876543210",
    defaults={"name": "Priya Sharma", "email": "priya@example.com", "address": "123 MG Road, Bangalore"}
)
c2, _ = Customer.objects.get_or_create(
    phone="9123456780",
    defaults={"name": "Rahul Verma", "email": "rahul@example.com", "address": "456 Brigade Road, Bangalore"}
)

# Technicians
t1, _ = Technician.objects.get_or_create(
    phone="9988776655",
    defaults={"name": "Ravi Kumar", "email": "ravi@example.com", "available": True}
)
t2, _ = Technician.objects.get_or_create(
    phone="9876543211",
    defaults={"name": "Suresh Babu", "email": "suresh@example.com", "available": True}
)

# Bookings
b1, _ = Booking.objects.get_or_create(
    customer=c1,
    device_type="iPhone 13",
    problem="screen cracked",
    location="123 MG Road, Bangalore",
    defaults={"urgency": "normal", "status": "pending", "technician": t1}
)
b2, _ = Booking.objects.get_or_create(
    customer=c2,
    device_type="Samsung Galaxy S21",
    problem="battery draining",
    location="456 Brigade Road, Bangalore",
    defaults={"urgency": "urgent", "status": "pending"}
)

# Jobs linked to bookings
Job.objects.get_or_create(booking=b1, technician=t1, defaults={"status": "pending"})
Job.objects.get_or_create(booking=b2, technician=t2, defaults={"status": "pending"})

print("Seeded customers:", Customer.objects.count())
print("Seeded technicians:", Technician.objects.count())
print("Seeded bookings:", Booking.objects.count())
print("Seeded jobs:", Job.objects.count())
