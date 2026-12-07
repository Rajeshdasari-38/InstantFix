from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Customer, Technician, Booking, Job
from .serializers import CustomerSerializer, TechnicianSerializer, BookingSerializer, JobSerializer


@api_view(["GET"])
def customer_lookup(request):
    q = request.GET.get("q", "")
    customer = Customer.objects.filter(phone=q).first() or Customer.objects.filter(email=q).first()
    if customer:
        return Response(CustomerSerializer(customer).data)
    return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["GET"])
def technician_detail(request, tech_id):
    try:
        tech = Technician.objects.get(id=tech_id)
        return Response(TechnicianSerializer(tech).data)
    except Technician.DoesNotExist:
        return Response({"error": "Technician not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["GET"])
def get_jobs(request):
    tech_id = request.GET.get("technician_id")
    status_filter = request.GET.get("status")
    jobs = Job.objects.all()
    if tech_id:
        jobs = jobs.filter(technician_id=tech_id)
    if status_filter:
        jobs = jobs.filter(status=status_filter)
    return Response(JobSerializer(jobs, many=True).data)


@api_view(["POST"])
def create_quote(request):
    device_type = request.data.get("device_type", "")
    problem = request.data.get("problem", "")
    urgency = request.data.get("urgency", "normal")
    base_price = 1000
    if "screen" in problem.lower():
        base_price += 500
    if urgency == "urgent":
        base_price += 300
    eta = "1 hour" if urgency == "urgent" else "2 hours"
    return Response({"price": base_price, "eta": eta})


@api_view(["POST"])
def create_booking(request):
    customer_id = request.data.get("customer_id")
    device_type = request.data.get("device_type")
    problem = request.data.get("problem")
    location = request.data.get("location")
    urgency = request.data.get("urgency", "normal")

    try:
        customer = Customer.objects.get(id=customer_id)
    except Customer.DoesNotExist:
        return Response({"error": "Customer not found"}, status=status.HTTP_404_NOT_FOUND)

    booking = Booking.objects.create(
        customer=customer,
        device_type=device_type,
        problem=problem,
        location=location,
        urgency=urgency,
        status="pending"
    )
    return Response(BookingSerializer(booking).data, status=status.HTTP_201_CREATED)


@api_view(["GET"])
def track_repair(request, booking_id):
    try:
        booking = Booking.objects.get(id=booking_id)
        return Response(BookingSerializer(booking).data)
    except Booking.DoesNotExist:
        return Response({"error": "Booking not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["POST"])
def accept_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id)
        job.status = "accepted"
        job.save()
        return Response({"ok": True, "status": job.status})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["POST"])
def reject_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id)
        job.status = "rejected"
        job.save()
        return Response({"ok": True, "status": job.status})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["PATCH"])
def update_job(request, job_id):
    try:
        job = Job.objects.get(id=job_id)
        new_status = request.data.get("status")
        if new_status:
            job.status = new_status
            job.save()
        return Response({"ok": True, "status": job.status})
    except Job.DoesNotExist:
        return Response({"error": "Job not found"}, status=status.HTTP_404_NOT_FOUND)


@api_view(["POST"])
def get_diagnostics(request):
    device_type = request.data.get("device_type", "")
    problem = request.data.get("problem", "")
    steps = f"1. Power off the {device_type}.\n2. Check for physical damage.\n3. Run hardware diagnostic.\n4. Replace faulty component."
    return Response({"steps": steps})


@api_view(["GET"])
def get_parts(request):
    name = request.GET.get("name", "")
    parts = [
        {"name": "iPhone 13 Display", "price": 4500, "available": True},
        {"name": "Samsung Battery", "price": 1200, "available": True},
    ]
    if name:
        parts = [p for p in parts if name.lower() in p["name"].lower()]
    return Response(parts)


@api_view(["GET"])
def get_history(request):
    user_id = request.GET.get("user_id")
    role = request.GET.get("role", "customer")
    if role == "customer":
        bookings = Booking.objects.filter(customer_id=user_id)
        return Response(BookingSerializer(bookings, many=True).data)
    else:
        jobs = Job.objects.filter(technician_id=user_id)
        return Response(JobSerializer(jobs, many=True).data)


@api_view(["GET"])
def check_availability(request):
    location = request.GET.get("location")
    date = request.GET.get("date")
    return Response({"location": location, "date": date, "available": True, "slots": ["10:00", "14:00", "16:00"]})


@api_view(["POST"])
def send_notification(request):
    user_id = request.data.get("user_id")
    channel = request.data.get("channel")
    message = request.data.get("message")
    return Response({"ok": True, "sent_to": user_id, "channel": channel})