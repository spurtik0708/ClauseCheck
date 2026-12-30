# ClauseCheck
Exact-citation assistant for public RBI KYC Directions 2025.
Live: https://spurtik0708.github.io/ClauseCheck/ · Docs: PROJECT.md
788 clauses · BM25 hit@5 93.3% · citation accuracy 84.4% ·
correct refusals 12/15 · extractive only, weak support = not found.
Source: RBI acknowledged. Not legal advice. $0, no API keys.
Run: cd backend && pip install -r requirements.txt && uvicorn app.main:app
Tests: python -m pytest -q · Eval: python -m app.evaluate

## Fixes 2026-12-30 (generated results)
- Demo Ask runs BM25 in the browser over all 788 clauses (same tokeniser/idf/threshold 9.5 as Python; parity test in backend/tests/test_fixes.py).
- Entity named in the question is detected and filtered; otherwise the entity shown is stated.
- Paraphrase evaluation: 40 questions (30 answerable across 10 entities, 10 off-topic banking).
  Threshold tuned on 20, reported on other 20: citation 11/15,
  refusals 2/5 (data/results_paraphrase.json).
- Clause text no longer truncated at 4000 characters (75 clauses were); answers are sentence-boundary excerpts.
