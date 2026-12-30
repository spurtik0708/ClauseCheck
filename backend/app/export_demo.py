import json,pathlib
from app.answer import answer
from app.evaluate import run
qs=["Commercial Banks periodic updation KYC risk based","Commercial Banks V-CIP new customer onboarding","What is RBI repo rate today"]
samples=[dict(q=q,**answer(q)) for q in qs]
out=pathlib.Path(__file__).resolve().parents[2]/"frontend"/"public"/"demo.json"
out.write_text(json.dumps(dict(label="Saved real outputs, static demo, RBI KYC Directions 2025",results=run(),samples=samples),indent=1))
print("wrote",out)
