"""Interactive chat with Maggie.

Run:  python chat.py

Reads .env, then lets you talk to Maggie. Type 'quit' to exit.

If no valid ANTHROPIC_API_KEY is configured, Maggie runs in OFFLINE mode
with a simple scripted brain so you can still see and test the flows.
"""
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT_ROOT))

try:
    from dotenv import load_dotenv
    load_dotenv(override=True)
except Exception:
    pass


def _key_looks_valid() -> bool:
    key = os.getenv("ANTHROPIC_API_KEY", "")
    return key.startswith("sk-ant-") and len(key) > 30


# --------------------------------------------------------------------------
# Offline brain — a simple state machine so the conversation flows work
# without a paid API key.
# --------------------------------------------------------------------------
class OfflineMaggie:
    def __init__(self):
        self.role = None
        self.data = {}
        self.step = "role"

    def reply(self, text: str) -> str:
        t = text.lower().strip()

        if self.step == "role":
            if "tech" in t:
                self.role = "technician"
                self.step = "tech_id"
                return "Great — please give me your technician ID (e.g. T001)."
            if "cust" in t or "customer" in t:
                self.role = "customer"
                self.step = "cust_phone"
                return "Welcome! Can you share the phone number on your account?"
            return "Hi, I'm Maggie from InstantFix. Are you a customer or a technician?"

        if self.step == "tech_id":
            self.data["tech_id"] = text.strip()
            self.step = "tech_jobs"
            return (
                f"Thanks {self.data['tech_id']}. You have 1 pending job: "
                "J1 — iPhone 13, screen cracked. Say 'accept J1' to take it, "
                "or 'diagnose' for troubleshooting steps."
            )

        if self.step == "tech_jobs":
            if "accept" in t:
                self.step = "tech_status"
                return (
                    "Job J1 accepted. Update me as you go: "
                    "'en route', 'arrived', 'repairing', or 'completed'."
                )
            if "diagnose" in t or "diagnostic" in t:
                return (
                    "iPhone 13 cracked screen: power off, check for digitizer "
                    "damage, confirm touch response at edges, then replace the "
                    "display assembly. Parts available: OEM display — ₹4,500."
                )
            return "You can say 'accept J1' or 'diagnose'."

        if self.step == "tech_status":
            if any(w in t for w in ("route", "arrived", "repair", "complete")):
                return f"Status updated to '{text.strip()}'. Anything else?"
            return "Tell me a status: en route, arrived, repairing, or completed."

        if self.step == "cust_phone":
            self.data["phone"] = text.strip()
            self.step = "cust_device"
            return "Found your account. What device needs repairing and what's the problem?"

        if self.step == "cust_device":
            self.data["device"] = text.strip()
            self.step = "cust_quote"
            return (
                "Thanks. Estimated quote: ₹1,200, ETA about 2 hours. "
                "Shall I book a technician? (yes/no)"
            )

        if self.step == "cust_quote":
            if "yes" in t or "y" == t:
                self.step = "cust_location"
                return "Great — what's the service address?"
            return "No problem. Anything else I can help with?"

        if self.step == "cust_location":
            self.data["location"] = text.strip()
            self.step = "cust_done"
            return (
                "Booked! Reference B1. A technician will be assigned shortly. "
                "Ask me 'track B1' any time for the status."
            )

        if self.step == "cust_done":
            if "track" in t:
                return "Booking B1 status: technician assigned, arriving soon."
            return "Anything else? You can say 'track B1' to check the status."

        return "Sorry, I didn't catch that."


def main():
    print("=" * 60)
    if _key_looks_valid():
        print("  Maggie — LIVE mode (using your Anthropic API key)")
    else:
        print("  Maggie — OFFLINE mode (no valid API key configured)")
    print("  Type 'quit' to exit")
    print("=" * 60)

    if _key_looks_valid():
        from langchain_core.messages import HumanMessage
        from maggie.agents.maggie_agent import maggie

        conversation_id = f"cli-{os.getpid()}"
        print("\nMaggie: Hi, I'm Maggie from InstantFix. Are you a customer or a technician?\n")
        role = "unknown"
        history = []
        while True:
            try:
                user = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if user.lower() in ("quit", "exit"):
                break
            history.append(HumanMessage(content=user))
            low = user.lower()
            if role == "unknown":
                if "tech" in low:
                    role = "technician"
                elif "cust" in low:
                    role = "customer"
            state = {
                "role": role,
                "user_id": None,
                "conversation_id": conversation_id,
                "messages": history,
                "context": {},
                "intent": None,
                "current_step": None,
                "escalated": False,
                "pending_confirmation": None,
            }
            try:
                result = maggie.invoke(state, config={"configurable": {"thread_id": conversation_id}})
                reply = result["messages"][-1].content
                if isinstance(reply, list):
                    reply = " ".join(part.get("text", "") if isinstance(part, dict) else str(part) for part in reply)
                print(f"\nMaggie: {reply}\n")
            except Exception as e:
                print(f"\n[error talking to the model: {e}]\n")
    else:
        bot = OfflineMaggie()
        print(f"\nMaggie: {bot.reply('')}\n")
        while True:
            try:
                user = input("You: ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if user.lower() in ("quit", "exit"):
                break
            print(f"\nMaggie: {bot.reply(user)}\n")

    print("Goodbye!")


if __name__ == "__main__":
    main()
