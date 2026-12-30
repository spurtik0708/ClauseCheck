import React,{useEffect,useState} from "react";import{createRoot}from"react-dom/client";
function App(){const[d,setD]=useState<any>(null);const[q,setQ]=useState("");const[a,setA]=useState<any>(null);
useEffect(()=>{fetch(import.meta.env.BASE_URL+"demo.json").then(r=>r.json()).then(setD)},[]);
const ask=()=>{const s=q.toLowerCase();const hit=d?.samples.find((x:any)=>s.split(" ").filter((w:string)=>w.length>3&&x.q.toLowerCase().includes(w)).length>=2);
setA(hit||{answer:"not found in saved demo samples — run backend for live query",citation:null});};
if(!d)return<p>Loading…</p>;
return<main style={{fontFamily:"system-ui",maxWidth:900,margin:"auto",padding:24}}>
<h1>ClauseCheck</h1><p>{d.label}</p><p>Source: Reserve Bank of India, acknowledged. Not legal advice.</p>
<input style={{width:"80%",padding:10}} placeholder="Ask about RBI KYC Directions…" value={q} onChange={e=>setQ(e.target.value)}/>
<button onClick={ask}>Ask</button>
{a&&<section><h2>Answer</h2><p style={{background:"#fff3cd",padding:12}}>{a.answer}</p>
{a.citation&&<p>Citation: {a.citation.title}, clause {a.citation.clause}, {a.citation.date} — <a href={a.citation.source_url}>RBI source</a></p>}</section>}
<h2>Results</h2><pre>{JSON.stringify(d.results,null,1)}</pre>
<h2>Saved samples</h2>{d.samples.map((s:any,i:number)=><div key={i}><b>{s.q}</b><p>{s.answer.slice(0,300)}…</p></div>)}
</main>}
createRoot(document.getElementById("root")!).render(<App/>);
