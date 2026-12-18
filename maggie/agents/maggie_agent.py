"""Maggie AI agent — LangGraph-based, role-aware, tool-using."""
import os
import sys

# Stub ormsgpack before langgraph imports it (Windows DLL blocked)
class _FakeMsgpack:
    OPT_NON_STR_KEYS = 0
    OPT_PASSTHROUGH_DATACLASS = 0
    OPT_PASSTHROUGH_DATETIME = 0
    OPT_PASSTHROUGH_ENUM = 0
    OPT_PASSTHROUGH_UUID = 0
    def packb(self, *a, **k): raise RuntimeError("ormsgpack stub: packb")
    def unpackb(self, *a, **k): raise RuntimeError("ormsgpack stub: unpackb")
    def Ext(self, *a, **k): raise RuntimeError("ormsgpack stub: Ext")

sys.modules["ormsgpack"] = _FakeMsgpack()

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import SystemMessage
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from langgraph.checkpoint.memory import InMemorySaver as MemorySaver

from maggie.state.schema import MaggieState
from maggie.tools.customer_tools import *
from maggie.tools.technician_tools import *
from maggie.tools.shared_tools import *

CUSTOMER_TOOLS = [lookup_customer, get_quote, create_booking, track_repair, answer_faq,
                  get_repair_history, check_availability, send_notification]
TECH_TOOLS = [lookup_technician, get_assigned_jobs, accept_job, reject_job,
              update_job_status, get_diagnostics, get_parts_info,
              get_repair_history, check_availability, send_notification]

llm = ChatAnthropic(
    model=os.getenv("MAGGIE_MODEL", "claude-sonnet-5-5"),
    temperature=0.2,
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    base_url=os.getenv("ANTHROPIC_BASE_URL"),
)


def router(state: MaggieState) -> str:
    if state.get("escalated"):
        return "escalate"
    role = state.get("role", "unknown")
    if role == "customer":
        return "customer"
    if role == "technician":
        return "technician"
    return "identify"


def identify_node(state: MaggieState):
    sys = SystemMessage(content="You are Maggie. Ask whether the user is a customer or technician, then collect their id.")
    resp = llm.invoke([sys] + state["messages"])
    return {"messages": [resp], "current_step": "identify"}


def customer_node(state: MaggieState):
    bound = llm.bind_tools(CUSTOMER_TOOLS)
    sys = SystemMessage(content="You are Maggie, InstantFix customer assistant. Be helpful, confirm before booking.")
    resp = bound.invoke([sys] + state["messages"])
    return {"messages": [resp], "current_step": "customer"}


def technician_node(state: MaggieState):
    bound = llm.bind_tools(TECH_TOOLS)
    sys = SystemMessage(content="You are Maggie, InstantFix technician assistant. Be concise and action-oriented.")
    resp = bound.invoke([sys] + state["messages"])
    return {"messages": [resp], "current_step": "technician"}


def escalate_node(state: MaggieState):
    msg = SystemMessage(content="Escalating to a human agent. Summarize the issue for handoff.")
    resp = llm.invoke([msg] + state["messages"])
    return {"messages": [resp], "escalated": True}


def build_graph():
    g = StateGraph(MaggieState)
    g.add_node("identify", identify_node)
    g.add_node("customer", customer_node)
    g.add_node("technician", technician_node)
    g.add_node("escalate", escalate_node)
    g.add_node("tools", ToolNode(CUSTOMER_TOOLS + TECH_TOOLS))

    g.set_entry_point("identify")
    g.add_conditional_edges("identify", router, {"customer": "customer", "technician": "technician", "identify": "identify", "escalate": "escalate"})
    g.add_conditional_edges("customer", lambda s: "tools" if (s["messages"][-1].tool_calls) else "end", {"tools": "tools", "end": END})
    g.add_conditional_edges("technician", lambda s: "tools" if (s["messages"][-1].tool_calls) else "end", {"tools": "tools", "end": END})
    def after_tools(s):
        return "technician" if s.get("role") == "technician" else "customer"
    g.add_conditional_edges("tools", after_tools, {"customer": "customer", "technician": "technician"})
    g.add_edge("escalate", END)
    return g.compile()


maggie = build_graph()