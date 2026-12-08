# LifeOS architecture

## Current starter
- **React + TypeScript + Vite**: responsive personal dashboard, local task interaction, eight UI languages and locale-aware currency formatting.
- **FastAPI + Pydantic**: typed REST endpoints for health, tasks and currency preferences. The starter uses an in-memory repository so it runs without provisioning a database.
- **CI**: GitHub Actions runs frontend unit tests/build and backend API tests on pushes and pull requests.

## Target production architecture
```mermaid
flowchart LR
  U[Browser / PWA] --> FE[React + TypeScript]
  FE --> API[FastAPI]
  API --> PG[(PostgreSQL + pgvector)]
  API --> OBJ[(Encrypted object storage)]
  API --> Q[Redis queue]
  Q --> W[Document / reminder workers]
  W --> OCR[OCR + structured extraction]
  W --> LLM[Evidence-grounded AI]
  API --> CAL[Calendar integrations]
```

## Currency and locale model
Amounts are stored as decimal values together with an ISO 4217 currency code. Never store formatted currency strings as the source of truth. UI formatting uses `Intl.NumberFormat` and `Intl.DisplayNames`; FX conversion is a separate concern and should retain provider, base currency, quote currency, timestamp and rate.

## Safety and trust
- AI outputs should retain document/page evidence and confidence metadata.
- Require explicit human approval before sending messages, sharing files, booking or making payments.
- Encrypt sensitive documents at rest and in transit; isolate each user's records at the database layer.
- Use synthetic documents in demos and tests. Never commit personal identity or financial documents.

## Next milestones
1. PostgreSQL persistence and Alembic migrations.
2. Authentication, user/tenant isolation and audit events.
3. Upload pipeline, OCR and evidence-linked extraction.
4. Redis/Celery jobs, reminders and retry/idempotency controls.
5. Calendar OAuth integration and consent-driven actions.
6. RAG evaluation dataset, groundedness tests and latency/quality report.
