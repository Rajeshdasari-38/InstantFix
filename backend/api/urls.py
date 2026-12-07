from django.urls import path
from . import views

urlpatterns = [
    path("customers/lookup/", views.customer_lookup),
    path("technicians/<str:tech_id>/", views.technician_detail),
    path("jobs/", views.get_jobs),
    path("quotes/", views.create_quote),
    path("bookings/", views.create_booking),
    path("bookings/<int:booking_id>/", views.track_repair),
    path("jobs/<int:job_id>/accept/", views.accept_job),
    path("jobs/<int:job_id>/reject/", views.reject_job),
    path("jobs/<int:job_id>/", views.update_job),
    path("diagnostics/", views.get_diagnostics),
    path("parts/", views.get_parts),
    path("history/", views.get_history),
    path("availability/", views.check_availability),
    path("notifications/", views.send_notification),
]