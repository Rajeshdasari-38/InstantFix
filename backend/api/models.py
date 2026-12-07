from django.db import models
from django.contrib.auth.models import User


class Customer(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, unique=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Technician(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("technician_assigned", "Technician Assigned"),
        ("en_route", "En Route"),
        ("arrived", "Arrived"),
        ("diagnosing", "Diagnosing"),
        ("repairing", "Repairing"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="bookings")
    technician = models.ForeignKey(Technician, on_delete=models.SET_NULL, null=True, blank=True)
    device_type = models.CharField(max_length=50)
    problem = models.TextField()
    location = models.CharField(max_length=200)
    urgency = models.CharField(max_length=20, default="normal")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="pending")
    estimated_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    eta = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Booking {self.id} - {self.customer.name}"


class Job(models.Model):
    STATUS_CHOICES = Booking.STATUS_CHOICES

    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name="jobs")
    technician = models.ForeignKey(Technician, on_delete=models.CASCADE, related_name="jobs")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="pending")
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Job {self.id} - {self.booking.customer.name}"