"""Tools Maggie uses for the technician side."""
import os, httpx
from langchain_core.tools import tool

BASE = os.getenv("INSTANTFIX_API_BASE", "http://localhost:8000/api")
TOKEN = os.getenv("INSTANTFIX_SERVICE_TOKEN", "")


def _headers():
    return {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}


@tool
def lookup_technician(tech_id: str) -> dict:
    """Look up a technician by id."""
    r = httpx.get(f"{BASE}/technicians/{tech_id}/", headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def get_assigned_jobs(tech_id: str) -> list:
    """Get jobs assigned to a technician."""
    r = httpx.get(f"{BASE}/jobs/", params={"technician_id": tech_id, "status": "pending"}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def accept_job(job_id: str, tech_id: str) -> dict:
    """Accept a job assignment."""
    r = httpx.post(f"{BASE}/jobs/{job_id}/accept/", json={"technician_id": tech_id}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def reject_job(job_id: str, tech_id: str, reason: str = "") -> dict:
    """Reject a job assignment."""
    r = httpx.post(f"{BASE}/jobs/{job_id}/reject/", json={"technician_id": tech_id, "reason": reason}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def update_job_status(job_id: str, status: str) -> dict:
    """Update job status (en_route, arrived, diagnosing, repairing, completed)."""
    r = httpx.patch(f"{BASE}/jobs/{job_id}/", json={"status": status}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()


@tool
def get_diagnostics(device_type: str, problem: str) -> str:
    """Get troubleshooting/diagnostic steps for a device problem."""
    r = httpx.post(f"{BASE}/diagnostics/", json={"device_type": device_type, "problem": problem}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json().get("steps", "")


@tool
def get_parts_info(part_name: str) -> dict:
    """Check parts availability and pricing."""
    r = httpx.get(f"{BASE}/parts/", params={"name": part_name}, headers=_headers(), timeout=10)
    r.raise_for_status()
    return r.json()