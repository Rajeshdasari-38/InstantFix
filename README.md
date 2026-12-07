# InstantFix — Maggie AI Assistant

AI assistant (Maggie) for the InstantFix platform, serving **customers** and **technicians**.

## Stack
- Backend: Django + DRF + PostgreSQL
- AI: LangChain + LangGraph + Anthropic Claude
- Messaging: RabbitMQ (planned)
- Mobile/Web: React (web), Flutter (mobile)

## Structure
```
InstantFix/
├── backend/          # Django project
├── maggie/           # AI assistant (LangGraph)
│   ├── agents/       # Maggie graph
│   ├── tools/        # customer/technician/shared tools
│   ├── state/        # state schema
│   ├── memory/       # long-term memory
│   └── prompts/      # system prompts
├── docs/
├── MAGGIE_WORKFLOWS.md
├── requirements.txt
└── .env.example
```

## Setup
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env   # fill in values
cd backend && python manage.py migrate && python manage.py runserver
```

## Maggie
See `MAGGIE_WORKFLOWS.md` for customer/technician flows and tool list.