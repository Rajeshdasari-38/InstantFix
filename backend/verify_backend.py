"""Verify backend is working."""
import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'instantfix.settings')
sys.path.insert(0, os.path.dirname(__file__))
django.setup()

from api.models import Customer, Technician, Booking
print("Customers:", Customer.objects.count())
print("Technicians:", Technician.objects.count())
print("Bookings:", Booking.objects.count())

from rest_framework.test import APIClient
client = APIClient()
client.force_authenticate(user=None)

# Test customer lookup
resp = client.get('/api/customers/lookup/?q=9876543210')
print("Customer lookup status:", resp.status_code)
print("Customer lookup data:", resp.data)

# Test technician detail
resp = client.get('/api/technicians/1/')
print("Technician detail status:", resp.status_code)
print("Technician detail data:", resp.data)

# Test jobs
resp = client.get('/api/jobs/')
print("Jobs status:", resp.status_code)
print("Jobs data:", resp.data)

# Test create booking
resp = client.post('/api/bookings/', {
    'customer_id': 1,
    'device_type': 'iPhone 13',
    'problem': 'screen cracked',
    'location': 'Test location',
    'urgency': 'normal'
})
print("Create booking status:", resp.status_code)
print("Create booking data:", resp.data)

# Test accept/reject job (job may not exist, that's ok)
resp = client.post('/api/jobs/1/accept/')
print("Accept job status:", resp.status_code)
print("Accept job data:", resp.data)

resp = client.post('/api/jobs/1/reject/')
print("Reject job status:", resp.status_code)
print("Reject job data:", resp.data)

print("\nBackend verification complete!")