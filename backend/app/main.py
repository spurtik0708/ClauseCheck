from fastapi import FastAPI
from app.answer import answer
from app.retrieval import Index, load
app=FastAPI(title="ClauseCheck")
idx=Index(load())
@app.get("/health")
def health(): return {"status":"ok","clauses":len(idx.r)}
@app.get("/ask")
def ask(q:str): return answer(q)
@app.get("/search")
def search(q:str,method:str="bm25"):
    m=getattr(idx,method,idx.bm25)
    return [{"entity":r["entity"],"clause":r["clause"],"score":s,"source_url":r["source_url"]} for r,s in m(q)]
