"""Fetch RBI KYC Directions, split into clauses. Source: RBI, acknowledged."""
import json, re, pathlib, urllib.request
from html.parser import HTMLParser
from app.documents import DOCS, url
class Text(HTMLParser):
    def __init__(self): super().__init__(); self.out=[]; self.skip=False
    def handle_starttag(self,t,a):
        if t in ("script","style"): self.skip=True
        if t in ("p","br","tr","div","li"): self.out.append("\n")
    def handle_endtag(self,t):
        if t in ("script","style"): self.skip=False
    def handle_data(self,d):
        if not self.skip and d.strip(): self.out.append(d.strip())
def fetch(u):
    req=urllib.request.Request(u,headers={"User-Agent":"ClauseCheck research"})
    return urllib.request.urlopen(req,timeout=60).read().decode("utf-8","ignore")
def clauses(text):
    # numbered paragraphs: "42. ..." at line start
    parts=re.split(r"\n(?=(\d{1,3})\.\s+[A-Z])",text)
    out=[]
    for i in range(1,len(parts)-1,2):
        body=parts[i+1].strip()
        if len(body)>40: out.append((parts[i],re.sub(r"\s+"," ",body)[:4000]))
    return out
def ingest(out_path):
    records=[]
    for entity,ref,doc_id in DOCS:
        p=Text(); p.feed(fetch(url(doc_id)))
        text="\n".join(p.out)
        for num,body in clauses(text):
            records.append(dict(entity=entity,reference=ref,date="2025-11-28",
                clause=num,text=body,source_url=url(doc_id),
                title=f"RBI ({entity} – Know Your Customer) Directions, 2025"))
        print(entity, len([r for r in records if r['entity']==entity]))
    pathlib.Path(out_path).write_text(json.dumps(records,indent=1))
    return records
if __name__=="__main__":
    r=ingest(pathlib.Path(__file__).resolve().parents[2]/"data"/"clauses.json")
    print("total clauses",len(r))
