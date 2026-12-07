"""Test Maggie on the technician side.

Runs with a built-in mock of the Anthropic API so no real API key or
network access is needed. Just run:  python maggie\\tests\\test_technician.py
"""
import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest.mock import MagicMock, patch

PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))
os.chdir(PROJECT_ROOT)

# --- Mock Anthropic API ---------------------------------------------------

REPLY = "Hello technician! How can I help?"


class MockAnthropic(BaseHTTPRequestHandler):
    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        self.rfile.read(length)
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

# --- Mock the InstantFix REST API -----------------------------------------


def fake_get(url, params=None, headers=None, timeout=10):
    if "technicians" in url:
        return MagicMock(status_code=200, json=lambda: {"id": "T001", "name": "Ravi", "available": True})
    if "jobs" in url:
        return MagicMock(status_code=200, json=lambda: [
            {"id": "J1", "device": "iPhone 13", "problem": "screen cracked", "status": "pending"}
        ])
    return MagicMock(status_code=200, json=lambda: {})


def fake_post(url, json=None, headers=None, timeout=10):
    return MagicMock(status_code=200, json=lambda: {"ok": True, "status": "accepted"})


def fake_patch(url, json=None, headers=None, timeout=10):
    return MagicMock(status_code=200, json=lambda: {"ok": True, "status": (json or {}).get("status", "updated")})


with patch("httpx.get", side_effect=fake_get), \
     patch("httpx.post", side_effect=fake_post), \
     patch("httpx.patch", side_effect=fake_patch):

    from maggie.agents.maggie_agent import maggie

    state = {
        "role": "technician",
        "user_id": "T001",
        "conversation_id": "tech-test-1",
        "messages": [("user", "Hi Maggie, I'm technician T001. Show me my assigned jobs.")],
        "context": {},
        "intent": None,
        "current_step": None,
        "escalated": False,
        "pending_confirmation": None,
    }

    result = maggie.invoke(state, config={"configurable": {"thread_id": "tech-test-1"}})
    last = result["messages"][-1]
    text = last.content if isinstance(last.content, str) else last.content

    print("\n=== MAGGIE RESPONSE ===")
    print(text)
    print("=======================\n")

mock_server.shutdown()
time.sleep(0.1)
