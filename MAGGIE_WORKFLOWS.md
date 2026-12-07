# Maggie AI Assistant — Workflow Design (InstantFix)

## Roles
- **Customer** — books repairs, tracks status, gets quotes, asks FAQs.
- **Technician** — receives job offers, accepts/rejects, updates status, gets diagnostics & parts info.
- **Maggie** — routes by role, calls tools, maintains conversation memory, hands off to humans when needed.

## LLM
Claude Sonnet (Anthropic) via LangChain — strong tool calling + structured outputs.

## Integration
- REST APIs (Django) for state-changing actions (booking, status updates, assignment).
- Direct PostgreSQL read-only queries for context (history, availability).

## Customer Flow
1. Greet & identify customer (phone/email lookup).
2. Collect issue: device type, problem description, urgency, location.
3. Tool: `get_quote` -> returns estimated price & ETA.
4. Tool: `create_booking` -> creates repair request via REST.
5. Tool: `track_repair` -> status updates.
6. FAQ fallback: `answer_faq` (RAG over knowledge base).
7. Escalate to human support if unresolved.

## Technician Flow
1. Greet & identify technician (id lookup).
2. Tool: `get_assigned_jobs` -> list pending jobs.
3. Tool: `accept_job` / `reject_job`.
4. Tool: `update_job_status` (en_route, arrived, diagnosing, repairing, completed).
5. Tool: `get_diagnostics` (device-specific troubleshooting steps).
6. Tool: `get_parts_info` (availability & pricing).
7. Escalate to dispatcher if blocked.

## Shared Tools
- `lookup_customer`, `lookup_technician`
- `get_repair_history`, `check_availability`
- `send_notification` (SMS/email via third party)

## State (LangGraph)
- `role`: customer | technician | unknown
- `user_id`, `conversation_id`
- `messages` (chat history)
- `context` (fetched data)
- `intent`, `current_step`
- `escalated` flag

## Memory
- Short-term: LangGraph checkpoint (thread_id = conversation_id).
- Long-term: PostgreSQL `maggie_memory` table keyed by user_id.

## Safety / Guardrails
- Never fabricate prices or statuses — always call tools.
- Confirm before state-changing actions.
- PII redaction in logs.
- Rate limit per user.
