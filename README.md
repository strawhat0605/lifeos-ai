# LifeOS — Your personal life, intelligently organised

A privacy-first personal operations hub for tasks, deadlines, recurring payments and everyday decisions. This repository is an evolving portfolio starter built with React, TypeScript, Vite and FastAPI.

## Starter features
- Responsive dashboard with task capture, completion, removal and search
- Eight UI languages: English, Hindi, Marathi, German, Spanish, French, Japanese and Chinese
- ISO currency discovery and locale-aware formatting with `Intl.NumberFormat`
- FX quote adapter with dated rates, caching and safe fallback behavior
- FastAPI endpoints for tasks, health and currency preferences
- GitHub Actions CI for frontend tests/build and backend tests

## Run locally
Requirements: Node.js 22+, Python 3.11+.

Frontend:
```bash
cd frontend
npm install
npm run dev
```

API (another terminal):
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API docs: http://localhost:8000/docs

## Tests
```bash
cd frontend && npm install && npm test && npm run build
cd backend && pip install -r requirements.txt && pytest -q
```

## Current limitations
The API currently uses in-memory task storage; data resets when the server restarts. Authentication, user isolation, PostgreSQL persistence, OCR, RAG, calendar integrations and production deployment are roadmap items, not implemented features. FX conversion and currency formatting are separate concerns. Use synthetic data only; do not commit identity or financial documents.

## Roadmap
- [x] Responsive dashboard foundation
- [x] Eight-language UI foundation
- [x] Global currency formatting and FX adapter
- [x] FastAPI task API and automated backend tests
- [ ] PostgreSQL persistence and migrations
- [ ] Authentication and tenant isolation
- [ ] Document upload, OCR and evidence-linked extraction
- [ ] Deadline/reminder workers and calendar integrations
- [ ] Grounded AI assistant and evaluation suite
- [ ] Deployment, monitoring and security review

See `docs/ARCHITECTURE.md` and `CONTRIBUTING.md`. MIT licensed.