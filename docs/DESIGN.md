# ClauseCheck — Design (Phase 1)
Topic: KYC — 10 RBI KYC Directions 2025 (entity-specific, replaced 2016).
Reuse: RBI material may be reproduced accurately without modification
with acknowledgement, no endorsement implied (rbi.org.in Disclaimer).
Hyperlinking internal pages requires RBI permission per terms — flag:
public demo will acknowledge RBI, quote accurately, link source;
seek permission before commercial use. Not legal advice.
Pipeline: ingest HTML/PDF -> clause split (para no) -> store title/date/
ref/clause/text/source URL in Postgres+pgvector.
Retrieval compare: BM25 (rank_bm25), embeddings (free local
sentence-transformers, $0), hybrid RRF. No paid model without cost approval.
Answering: extractive quote + citation only; threshold -> "not found".
Never model memory. Optional LLM later only with cost approval.
Eval: 60 Q (45 answerable expected clause, 15 unanswerable), user verifies.
Metrics: hit@k, citation accuracy, unsupported rate, correct refusals.
UI: question, answer, highlighted clause, results page. Static demo
saved real outputs labelled. No keys in repo/browser.
Phases: documents, retrieval, eval set, answering, UI, deploy. Stop each.

## Documents (10, all 28 Nov 2025)
Commercial 13141, SFB 13109, Payments 13090, LAB 13064, RRB 13040,
UCB 13014, Rural Coop 12988, AIFI 12969, NBFC 12943, ARC 12927
https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=<id>
