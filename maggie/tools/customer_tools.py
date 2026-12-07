"""Tools Maggie uses for the customer side."""
import os, httpx
from langchain_core.tools import tool

BASE = os.getenv("INSTANTFIX_API_BASE", "http://localhost:8000/api")
TOKEN = os.getenv("INSTANTFIX_SERVICE_TOKEN", "")


def _headers():
    return {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}


@tool
def lookup_customer(phone_or_email: str) -> dict:
    """Look up a customer by phone or email."""
    r = httpx.get(f"{BASE}/customers/lookup/", params={"q": phone_or_email}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def get_quote(device_type: str, problem: str, urgency: str = "normal") -> dict:
    """Get a repair quote (estimated price & ETA) for a device problem."""
    r = httpx.post(f"{BASE}/quotes/", json={"device_type": device_type, "problem": problem, "urgency": urgency}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def create_booking(customer_id: str, device_type: str, problem: str, location: str, urgency: str = "normal") -> dict:
    """Create a repair booking for a customer."""
    r = httpx.post(f"{BASE}/bookings/", json={"customer_id": customer_id, "device_type": device_type, "problem": problem, "location": location, "urgency": urgency}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def track_repair(booking_id: str) -> dict:
    """Track the status of a repair booking."""
    r = httpx.get(f"{BASE}/bookings/{booking_id}/", headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def answer_faq(question: str) -> str:
    """Answer a frequently asked question about InstantFix services."""
    # Placeholder: replace with RAG over knowledge base
    return "I don't have that info yet — please contact support."