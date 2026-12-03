"""Small PubMed lookup helper: prints top hits and whether each PMID is in the protocol-string result set."""
import requests, sys, json, time
EU="https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
def _get(url, params):
    for i in range(6):
        try:
            r=requests.get(url,params=params,timeout=60)
            if r.status_code==200:
                j=r.json()
                if 'error' not in j: return j
        except Exception: pass
        time.sleep(1.5*(i+1))
    raise RuntimeError("eutils failed")
def search(term, n=8):
    r=_get(EU+"esearch.fcgi",dict(db="pubmed",term=term,retmode="json",retmax=n))['esearchresult']
    ids=r['idlist']
    if not ids: return r['count'],[]
    time.sleep(0.4)
    s=_get(EU+"esummary.fcgi",dict(db="pubmed",id=",".join(ids),retmode="json"))['result']
    return r['count'],[(i,s[i].get('sortfirstauthor',''),s[i].get('pubdate','')[:4],s[i].get('source',''),s[i].get('title','')) for i in ids]
if __name__=="__main__":
    prot=set(x['pmid'] for x in json.load(open('search/union_records.json')) if x.get('source_protocol'))
    for q in sys.argv[1:]:
        c,res=search(q)
        print(f"\n### {q}  (n={c})")
        for i,a,y,j,t in res: print(f"  {i} {'IN ' if i in prot else 'OUT'} {a} {y} {j}: {t[:150]}")
        time.sleep(0.5)
