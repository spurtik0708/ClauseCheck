import React,{useEffect,useState} from "react";import{createRoot}from"react-dom/client";
// @ts-ignore
import{buildIndex,answerBrowser}from"./bm25.js";
const css=`*{box-sizing:border-box}body{margin:0;font-family:Inter,system-ui;background:#07111f;color:#e8eef7}
.hero{padding:64px 24px;background:radial-gradient(800px 400px at 20% 0,#1d4ed866,transparent),linear-gradient(135deg,#07111f,#0b2a4a)}
.wrap{max-width:1100px;margin:auto;padding:24px}.badge{display:inline-block;background:#f59e0b;color:#111;padding:4px 10px;border-radius:999px;font-weight:700}
h1{font-size:56px;margin:16px 0}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.card{background:#0f2238;border:1px solid #1e3a5f;border-radius:16px;padding:20px}.big{font-size:36px;font-weight:800;color:#7dd3fc}
input{width:75%;padding:14px;border-radius:12px;border:1px solid #334155;background:#0f2238;color:#fff}
button{padding:14px 20px;border-radius:12px;border:0;background:#f59e0b;font-weight:800;cursor:pointer}
mark{background:#f59e0b;color:#111;padding:12px;display:block;border-radius:12px;line-height:1.6}
a{color:#7dd3fc}pre{white-space:pre-wrap}`;
function App(){const[d,setD]=useState<any>(null);const[q,setQ]=useState("");const[a,setA]=useState<any>(null);
useEffect(()=>{fetch(import.meta.env.BASE_URL+"demo.json").then(r=>r.json()).then(setD);fetch(import.meta.env.BASE_URL+"clauses.json").then(r=>r.json()).then(c=>setIdx(buildIndex(c)))},[]);const[idx,setIdx]=useState<any>(null);
const ask=()=>{if(!idx){setA({answer:"loading clauses…",citation:null});return}setA(answerBrowser(idx,q,d.threshold));};
if(!d)return<p style={{padding:24}}>Loading…</p>;const r=d.results;
return<div><style>{css}</style>
<header className="hero"><div className="wrap"><span className="badge">RBI KYC Directions 2025</span>
<h1>ClauseCheck</h1><p>Exact citations. No model memory. Weak support = not found.</p>
<p>{d.label} · Source: Reserve Bank of India, acknowledged. Not legal advice.</p></div></header>
<main className="wrap">
<div className="grid">
<div className="card"><div className="big">788</div>clauses · 10 Directions</div>
<div className="card"><div className="big">{(r.bm25.rate*100).toFixed(1)}%</div>BM25 hit@5</div>
<div className="card"><div className="big">{(r.answering.citation_accuracy*100).toFixed(1)}%</div>citation accuracy</div>
<div className="card"><div className="big">{r.answering.correct_refusals}/15</div>correct refusals</div></div>
<section className="card" style={{marginTop:24}}><h2>Ask ClauseCheck</h2>
<input placeholder="e.g. periodic updation KYC high risk" value={q} onChange={e=>setQ(e.target.value)}
onKeyDown={e=>e.key==="Enter"&&ask()}/> <button onClick={ask}>Ask</button>
{a&&<div><h3>Answer</h3><mark>{a.answer}</mark>
{a.note&&<p>{a.note}</p>}{a.citation&&<p>Citation: {a.citation.title}, clause {a.citation.clause} — <a href={a.citation.source_url}>RBI source</a></p>}</div>}
</section>
<section><h2>Retrieval comparison</h2><div className="grid">
{["bm25","embed","hybrid"].map(k=><div className="card" key={k}><b>{k}</b><div className="big">{(r[k].rate*100).toFixed(1)}%</div>{r[k].hit_at_5}/{r[k].total} hit@5</div>)}
</div></section>
<section><h2>Saved samples</h2>{d.samples.map((s:any,i:number)=>
<div className="card" key={i} style={{marginBottom:12}}><b>{s.q}</b><p>{s.answer.slice(0,400)}…</p>
{s.citation&&<a href={s.citation.source_url}>Clause {s.citation.clause} · RBI source</a>}</div>)}</section>
<footer><p>Extractive answers only · $0 · No API keys · GitHub: spurtik0708/ClauseCheck</p></footer>
</main></div>}
createRoot(document.getElementById("root")!).render(<App/>);
