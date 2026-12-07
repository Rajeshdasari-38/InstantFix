from typing import TypedDict, Literal, Optional, Annotated
from langgraph.graph.message import add_messages


class MaggieState(TypedDict):
    role: Literal["customer", "technician", "unknown"]
    user_id: Optional[str]
    conversation_id: str
    messages: Annotated[list, add_messages]
    context: dict
    intent: Optional[str]
    current_step: Optional[str]
    escalated: bool
    pending_confirmation: Optional[dict]