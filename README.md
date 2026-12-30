# ClauseCheck
Exact-citation assistant for public RBI KYC Directions 2025.
Live: https://spurtik0708.github.io/ClauseCheck/ · Docs: PROJECT.md
788 clauses · BM25 hit@5 93.3% · citation accuracy 84.4% ·
correct refusals 12/15 · extractive only, weak support = not found.
Source: RBI acknowledged. Not legal advice. $0, no API keys.
Run: cd backend && pip install -r requirements.txt && uvicorn app.main:app
Tests: python -m pytest -q · Eval: python -m app.evaluate
