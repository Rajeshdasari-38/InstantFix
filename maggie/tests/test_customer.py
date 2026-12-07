"""Test Maggie on the customer side.

Self-contained: mocks both the Anthropic API and the InstantFix REST API.
Run:  python maggie\\tests\\test_customer.py
"""
import json
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import MagicMock, patch

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
os.chdir(PROJECT_ROOT)

REPLY = "Hello! I can help you book a repair. What device needs fixing?"


class MockAnthropic(BaseHTTPRequestHandler):
    def do_POST(self):
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        body = {
            "id": "msg_mock",
            "type": "message",
            "role": "assistant",
            "model": "claude-sonnet-5-5",
            "content": [{"type": "text", "text": REPLY}],
            "stop_reason": "end_turn",
            "stop_sequence": None,
            "usage": {"input_tokens": 12, "output_tokens": 8},
        }
        payload = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, *args):
        pass


mock_server = HTTPServer(("127.0.0.1", 0), MockAnthropic)
mock_port = mock_server.server_address[1]
threading.Thread(target=mock_server.serve_forever, daemon=True).start()

os.environ["ANTHROPIC_API_KEY"] = "mock-key"
os.environ["ANTHROPIC_BASE_URL"] = f"http://127.0.0.1:{mock_port}/v1"
os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
os.environ["MAGGIE_MODEL"] = "claude-sonnet-5-5"


def fake_get(url, params=None, headers=None, timeout=10):
    if "customers/lookup" in url:
        return MagicMock(status_code=200, json=lambda: {"id": "C001", "name": "Priya", "phone": "9876543210"})
    if "bookings/" in url:
        return MagicMock(status_code=200, json=lambda: {"id": "B1", "status": "technician_assigned"})
    return MagicMock(status_code=200, json=lambda: {})


def fake_post(url, json=None, headers=None, timeout=10):
    if "quotes" in url:
        return MagicMock(status_code=200, json=lambda: {"price": 1200, "eta": "2 hours"})
    if "bookings" in url:
        return MagicMock(status_code=201, json=lambda: {"id": "B1", "status": "pending"})
    return MagicMock(status_code=200, json=lambda: {"ok": True})


with patch("httpx.get", side_effect=fake_get), patch("httpx.post", side_effect=fake_post):
    from maggie.agents.maggie_agent import maggie

    state = {
        "role": "customer",
        "user_id": "C001",
        "conversation_id": "cust-test-1",
        "messages": [("user", "Hi Maggie, my phone screen is cracked.")],
        "context": {},
        "intent": None,
        "current_step": None,
        "escalated": False,
        "pending_confirmation": None,
    }

    result = maggie.invoke(state, config={"configurable": {"thread_id": "cust-test-1"}})
    last = result["messages"][-1]
    print("\n=== MAGGIE RESPONSE (customer) ===")
    print(last.content if isinstance(last.content, str) else last.content)
    print("=================================\n")

mock_server.shutdown()
