from app.answer import answer
from app.evaluate import run
def test_answer_and_refusal():
    a=answer("Commercial Banks periodic updation KYC risk based")
    assert a["citation"]["clause"]=="42"
    assert answer("What is RBI repo rate today")["answer"]=="not found"
def test_eval(): assert run()["bm25"]["total"]==45
