"""Shared tools used by both customer and technician flows."""
import os, httpx
from langchain_core.tools import tool

BASE = os.getenv("INSTANTFIX_API_BASE", "http://localhost:8000/api")
TOKEN = os.getenv("INSTANTFIX_SERVICE_TOKEN", "")


def _headers():
    return {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}


@tool
def get_repair_history(user_id: str, role: str = "customer") -> list:
    """Get past repair history for a customer or technician."""
    r = httpx.get(f"{BASE}/history/", params={"user_id": user_id, "role": role}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def check_availability(location: str, date: str) -> dict:
    """Check technician availability at a location on a date."""
    r = httpx.get(f"{BASE}/availability/", params={"location": location, "date": date}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def send_notification(user_id: str, channel: str, message: str) -> dict:
    """Send a notification (sms/email) to a user."""
    r = httpx.post(f"{BASE}/notifications/", json={"user_id": user_id, "channel": channel, "message": message}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()