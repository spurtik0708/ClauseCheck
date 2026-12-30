// Browser BM25 mirroring backend/app/retrieval.py exactly (same tokeniser,
// idf, k1=1.2, b=0.75) and answer.py threshold/entity logic.
export const ALIASES={
 "Commercial Banks":["commercial bank","commercial banks"],
 "Small Finance Banks":["small finance bank","small finance banks","sfb"],
 "Payments Banks":["payments bank","payments banks","payment bank"],
 "Local Area Banks":["local area bank","local area banks","lab"],
 "Regional Rural Banks":["regional rural bank","regional rural banks","rrb","gramin bank"],
 "Urban Co-operative Banks":["urban co-operative bank","urban cooperative bank","urban co-operative banks","ucb"],
 "Rural Co-operative Banks":["rural co-operative bank","rural cooperative bank","rural co-operative banks"],
 "All India Financial Institutions":["all india financial institution","all india financial institutions","aifi"],
 "Non-Banking Financial Companies":["non-banking financial company","non-banking financial companies","nbfc"],
 "Asset Reconstruction Companies":["asset reconstruction company","asset reconstruction companies","arc"]};
export function detectEntity(q){const s=q.toLowerCase();let best=null,bestLen=0;
 for(const[e,aliases]of Object.entries(ALIASES))for(const a of aliases){
  const re=new RegExp("\\b"+a.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+"\\b");
  if(re.test(s)&&a.length>bestLen){best=e;bestLen=a.length}}return best}
const tok=s=>(s.toLowerCase().match(/[a-z0-9]+/g)||[]);
export function buildIndex(records){const docs=records.map(r=>tok(r.entity+" "+r.text));
 const df={};docs.forEach(d=>new Set(d).forEach(t=>df[t]=(df[t]||0)+1));
 const N=docs.length,avg=docs.reduce((a,d)=>a+d.length,0)/N,idf={};
 for(const[t,c]of Object.entries(df))idf[t]=Math.log(1+(N-c+0.5)/(c+0.5));
 const counts=docs.map(d=>{const c={};d.forEach(t=>c[t]=(c[t]||0)+1);return c});
 return{records,docs,counts,idf,avg}}
export function bm25(idx,q,k=5,entity=null){const qt=tok(q),scores=[];
 idx.docs.forEach((d,i)=>{if(entity&&idx.records[i].entity!==entity)return;
  let s=0;for(const t of qt){const c=idx.counts[i][t];
   if(c)s+=(idx.idf[t]||0)*c*2.2/(c+1.2*(0.25+0.75*d.length/idx.avg))}
  scores.push([s,i])});
 return scores.sort((a,b)=>b[0]-a[0]).slice(0,k).filter(([s])=>s>0)
  .map(([s,i])=>[idx.records[i],Math.round(s*1000)/1000])}
export function excerpt(text,q,limit=900){
 const sentences=text.split(/(?<=[.!?])\s+/),terms=new Set(tok(q));
 const ranked=sentences.map((s,i)=>[i,[...terms].filter(t=>tok(s).includes(t)).length])
  .sort((a,b)=>b[1]-a[1]).slice(0,3).map(([i])=>i).sort((a,b)=>a-b);
 let out="",total=0;for(const i of ranked){
  if(total+sentences[i].length>limit&&out)continue;out+=(out?" ":"")+sentences[i];total+=sentences[i].length}
 return out||sentences[0]}
export function answerBrowser(idx,q,threshold){
 const entity=detectEntity(q),hits=bm25(idx,q,5,entity);
 if(!hits.length||hits[0][1]<threshold)
  return{answer:"not found",citation:null,score:hits[0]?hits[0][1]:0,entity_detected:entity,
   entity_shown:null,note:entity?("No clause above threshold for "+entity):
   "Not found. Name an entity (e.g. NBFC, Payments Banks) to filter."};
 const[rec,score]=hits[0];
 return{answer:excerpt(rec.text,q),score,entity_detected:entity,entity_shown:rec.entity,
  note:entity?("Filtered to "+entity+"."):
   ("No entity named — showing "+rec.entity+". Name an entity to filter."),
  citation:{entity:rec.entity,clause:rec.clause,title:rec.title,date:rec.date,source_url:rec.source_url}}}
