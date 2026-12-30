"""40 paraphrased questions: tune threshold on first half, report on second."""
import json, pathlib
from app.retrieval import Index, load
from app.entities import detect_entity
DATA=pathlib.Path(__file__).resolve().parents[2]/"data"
def top(idx,q):
    hits=idx.bm25(q,k=5,entity=detect_entity(q))
    return hits[0] if hits else (None,0)
def run():
    qs=json.loads((DATA/"paraphrase_questions.json").read_text())
    idx=Index(load()); scored=[(q,*top(idx,q["q"])) for q in qs]
    tune,report=scored[::2],scored[1::2]  # interleaved halves, both mix entities/off-topic
    def metrics(rows,thr):
        ans=[r for r in rows if r[0]["answerable"]]; off=[r for r in rows if not r[0]["answerable"]]
        correct=sum(1 for q,rec,s in ans if s>=thr and rec and rec["entity"]==q["entity"] and rec["clause"]==q["clause"])
        refused=sum(1 for q,rec,s in off if s<thr)
        return correct,refused,len(ans),len(off)
    best=max((sum(metrics(tune,t)[:2]),-t,t) for t in [x/2 for x in range(0,41)])[2]
    tc,tr,ta,to=metrics(tune,best); rc,rr,ra,ro=metrics(report,best)
    out=dict(total=len(qs),tune_half=len(tune),report_half=len(report),
      tuned_threshold=best,
      tune=dict(correct_citations=tc,answerable=ta,correct_refusals=tr,off_topic=to),
      report=dict(correct_citations=rc,answerable=ra,citation_rate=round(rc/ra,4),
                  correct_refusals=rr,off_topic=ro,refusal_rate=round(rr/ro,4)),
      detail=[dict(q=q["q"],expected=[q["entity"],q["clause"]],
                   got=[rec["entity"],rec["clause"]] if rec else None,score=s)
              for q,rec,s in scored])
    (DATA/"results_paraphrase.json").write_text(json.dumps(out,indent=1))
    return out
if __name__=="__main__":
    o=run(); print(json.dumps({k:v for k,v in o.items() if k!="detail"},indent=1))
