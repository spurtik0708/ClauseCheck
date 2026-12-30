"""BM25, TF-IDF embedding vectors, hybrid RRF. Free, local."""
import json, math, pathlib, re
from collections import Counter
DATA=pathlib.Path(__file__).resolve().parents[2]/"data"/"clauses.json"
def load(): return json.loads(DATA.read_text())
def tok(s): return re.findall(r"[a-z0-9]+",s.lower())
class Index:
    def __init__(self,records):
        self.r=records; self.docs=[tok(x["entity"]+" "+x["text"]) for x in records]
        self.df=Counter(t for d in self.docs for t in set(d)); self.N=len(self.docs)
        self.avg=sum(len(d) for d in self.docs)/self.N
        self.idf={t:math.log(1+(self.N-c+0.5)/(c+0.5)) for t,c in self.df.items()}
        self.vecs=[]
        for d in self.docs:
            c=Counter(d); v={t:(1+math.log(n))*self.idf.get(t,0) for t,n in c.items()}
            norm=math.sqrt(sum(x*x for x in v.values())) or 1
            self.vecs.append({t:x/norm for t,x in v.items()})
    def bm25(self,q,k=5,entity=None):
        qt=tok(q); scores=[]
        for i,d in enumerate(self.docs):
            if entity and self.r[i]["entity"]!=entity: continue
            c=Counter(d); s=0
            for t in qt:
                if t in c: s+=self.idf.get(t,0)*c[t]*2.2/(c[t]+1.2*(0.25+0.75*len(d)/self.avg))
            scores.append((s,i))
        return [(self.r[i],round(s,3)) for s,i in sorted(scores,reverse=True)[:k] if s>0]
    def embed(self,q,k=5):
        c=Counter(tok(q)); v={t:(1+math.log(n))*self.idf.get(t,0) for t,n in c.items()}
        norm=math.sqrt(sum(x*x for x in v.values())) or 1
        v={t:x/norm for t,x in v.items()}
        scores=[(sum(v.get(t,0)*x for t,x in vec.items()),i) for i,vec in enumerate(self.vecs)]
        return [(self.r[i],round(s,3)) for s,i in sorted(scores,reverse=True)[:k] if s>0]
    def hybrid(self,q,k=5):
        rank={}
        for method in (self.bm25,self.embed):
            for pos,(rec,s) in enumerate(method(q,k=20)):
                key=(rec["entity"],rec["clause"]); rank[key]=rank.get(key,0)+1/(60+pos+1)
        by={(r["entity"],r["clause"]):r for r in self.r}
        return [(by[key],round(s,4)) for key,s in sorted(rank.items(),key=lambda x:-x[1])[:k]]
