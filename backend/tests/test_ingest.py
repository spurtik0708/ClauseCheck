import json, pathlib
def test_clauses():
    r=json.loads((pathlib.Path(__file__).resolve().parents[2]/"data"/"clauses.json").read_text())
    assert len(r)>700 and len({x['entity'] for x in r})==10
    assert all(x['source_url'].startswith("https://rbi.org.in") and x['clause'] for x in r)
