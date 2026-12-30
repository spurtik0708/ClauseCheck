import re
from app.retrieval import Index, load
from app.entities import detect_entity
_idx=None
THRESHOLD=9.5  # tuned on paraphrase tune-half, see results_paraphrase.json
def excerpt(text,q,limit=900):
    sentences=re.split(r'(?<=[.!?])\s+',text)
    terms=set(re.findall(r"[a-z0-9]+",q.lower()))
    ranked=sorted(range(len(sentences)),
        key=lambda i:-len(terms & set(re.findall(r"[a-z0-9]+",sentences[i].lower()))))
    chosen=[];total=0
    for i in sorted(ranked[:3]):
        if total+len(sentences[i])>limit and chosen: continue
        chosen.append(sentences[i]);total+=len(sentences[i])
    return " ".join(chosen) if chosen else sentences[0]
def answer(q,threshold=THRESHOLD):
    global _idx
    if _idx is None: _idx=Index(load())
    entity=detect_entity(q)
    hits=_idx.bm25(q,k=5,entity=entity)
    if not hits or hits[0][1]<threshold:
        return dict(answer="not found",citation=None,score=hits[0][1] if hits else 0,
                    entity_detected=entity,entity_shown=None,
                    note=("No clause above threshold for "+entity) if entity else
                         "Not found. Name an entity (e.g. NBFC, Payments Banks) to filter.")
    rec,score=hits[0]
    return dict(answer=excerpt(rec["text"],q),score=score,entity_detected=entity,
        entity_shown=rec["entity"],
        note=(f"Filtered to {entity}." if entity else
              f"No entity named — showing {rec['entity']}. Name an entity to filter."),
        citation=dict(entity=rec["entity"],clause=rec["clause"],
        title=rec["title"],date=rec["date"],source_url=rec["source_url"]))
