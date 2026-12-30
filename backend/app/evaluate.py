import json, pathlib
from app.retrieval import Index, load
from app.answer import answer
def run():
    qs=json.loads((pathlib.Path(__file__).resolve().parents[2]/"data"/"eval_questions.json").read_text())
    idx=Index(load()); out={}
    for name,method in [("bm25",idx.bm25),("embed",idx.embed),("hybrid",idx.hybrid)]:
        hit=0; total=0
        for q in qs:
            if not q["clause"]: continue
            total+=1
            if any(r["entity"]==q["entity"] and r["clause"]==q["clause"] for r,s in method(q["q"],k=5)): hit+=1
        out[name]=dict(hit_at_5=hit,total=total,rate=round(hit/total,4))
    correct_cite=unsupported=correct_refusal=0; ans_total=ref_total=0
    for q in qs:
        a=answer(q["q"])
        if q["clause"]:
            ans_total+=1
            if a["citation"] and a["citation"]["entity"]==q["entity"] and a["citation"]["clause"]==q["clause"]: correct_cite+=1
            elif a["citation"]: unsupported+=1
        else:
            ref_total+=1
            if a["answer"]=="not found": correct_refusal+=1
            else: unsupported+=1
    out["answering"]=dict(citation_accuracy=round(correct_cite/ans_total,4),
        correct_citations=correct_cite,answerable=ans_total,
        unsupported_answers=unsupported,
        correct_refusals=correct_refusal,unanswerable=ref_total,
        refusal_rate=round(correct_refusal/ref_total,4))
    return out
if __name__=="__main__":
    d=run(); p=pathlib.Path(__file__).resolve().parents[2]/"data"/"results.json"
    p.write_text(json.dumps(d,indent=1)); print(json.dumps(d,indent=1))
