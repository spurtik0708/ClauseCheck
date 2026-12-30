from app.retrieval import Index, load
_idx=None
def answer(q,threshold=10.0):
    global _idx
    if _idx is None: _idx=Index(load())
    hits=_idx.bm25(q,k=5)
    if not hits or hits[0][1]<threshold:
        return dict(answer="not found",citation=None,score=hits[0][1] if hits else 0)
    rec,score=hits[0]
    return dict(answer=rec["text"][:600],score=score,
        citation=dict(entity=rec["entity"],clause=rec["clause"],
        title=rec["title"],date=rec["date"],source_url=rec["source_url"]))
