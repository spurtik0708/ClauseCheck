from app.retrieval import Index, load
def test_retrieval():
    idx=Index(load())
    for m in (idx.bm25,idx.embed,idx.hybrid):
        r=m("periodic updation KYC high risk years")
        assert r and r[0][1]>0
