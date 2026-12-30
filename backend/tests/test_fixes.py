import json, pathlib, subprocess, sys
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
from app.answer import answer, excerpt, THRESHOLD
from app.entities import detect_entity
from app.ingest import clauses
ROOT=pathlib.Path(__file__).resolve().parents[2]

def test_browser_bm25_same_clause_as_python():
    qs=["NBFC periodic updation of KYC high risk","Payments Banks digital KYC application",
        "periodic updation KYC","ARC suspicious transaction software","what is repo rate"]
    script=f"""
import fs from 'fs';import {{buildIndex,answerBrowser}} from '{ROOT}/frontend/src/bm25.js';
const idx=buildIndex(JSON.parse(fs.readFileSync('{ROOT}/data/clauses.json')));
for(const q of {json.dumps(qs)}){{const a=answerBrowser(idx,q,{THRESHOLD});
 console.log(JSON.stringify([a.citation?a.citation.entity:null,a.citation?a.citation.clause:null,a.score]))}}"""
    out=subprocess.run(["node","--input-type=module","-e",script],
                       capture_output=True,text=True,check=True).stdout.strip().splitlines()
    for q,line in zip(qs,out):
        py=answer(q); js=json.loads(line)
        assert js[0]==(py["citation"]["entity"] if py["citation"] else None),q
        assert js[1]==(py["citation"]["clause"] if py["citation"] else None),q
        assert abs(js[2]-py["score"])<0.01,q

def test_entity_detected_and_filtered():
    assert detect_entity("NBFC KYC policy")=="Non-Banking Financial Companies"
    assert detect_entity("payments bank digital KYC")=="Payments Banks"
    a=answer("NBFC periodic updation of KYC")
    assert a["entity_shown"]=="Non-Banking Financial Companies"
    b=answer("periodic updation KYC")
    assert b["entity_detected"] is None and b["entity_shown"] in b["note"]

def test_paraphrase_eval_split():
    from app.evaluate_paraphrase import run
    o=run(); assert o["total"]==40 and o["tune_half"]==20 and o["report_half"]==20
    entities={x["expected"][0] for x in o["detail"] if x["expected"][0]}
    assert len(entities)==10
    assert o["tuned_threshold"]==THRESHOLD

def test_no_truncation_mid_sentence():
    long="9. "+"First sentence here. "*400
    got=clauses("\n"+long+"\n10. Next clause text that is long enough to keep here ok.")
    assert len(got[0][1])>4000
    data=json.loads((ROOT/"data/clauses.json").read_text())
    assert not any(len(x["text"])==4000 for x in data)
    a=answer("NBFC periodic updation of KYC high risk")
    assert a["answer"].rstrip().endswith((".", "!", "?"))

def test_entity_alias_whole_words_only():
    assert detect_entity("labour law KYC") is None
    assert detect_entity("search KYC") is None
    assert detect_entity("ARC KYC")=="Asset Reconstruction Companies"
    script=f"""import {{detectEntity}} from '{ROOT}/frontend/src/bm25.js';
console.log(JSON.stringify(['labour law KYC','search KYC','ARC KYC'].map(detectEntity)))"""
    out=subprocess.run(["node","--input-type=module","-e",script],
                       capture_output=True,text=True,check=True).stdout
    assert json.loads(out)==[None,None,"Asset Reconstruction Companies"]

def test_saved_results_match_fresh_run():
    from app.evaluate import run
    saved=json.loads((ROOT/"data/results.json").read_text())
    assert saved==run()
