"""Run a PubMed search via NCBI E-utilities and save full records.

Usage: python3 pubmed_fetch.py <query_file> <out_prefix>
Writes <out_prefix>.json (all records), <out_prefix>.csv, <out_prefix>.ris,
and <out_prefix>_log.json (date, count, query translation, warnings).
"""
import csv
import datetime
import json
import sys
import time
import xml.etree.ElementTree as ET

import requests

EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = dict(tool="sr_search_script")


def esearch(term):
    r = requests.post(EU + "esearch.fcgi", data=dict(db="pubmed", term=term, retmode="json",
                                                     retmax=10000, usehistory="y", **TOOL), timeout=120)
    r.raise_for_status()
    return r.json()["esearchresult"]


def text_of(el):
    return "".join(el.itertext()).strip() if el is not None else ""


def parse_article(pa):
    mc = pa.find("MedlineCitation")
    art = mc.find("Article")
    pmid = mc.findtext("PMID")
    title = text_of(art.find("ArticleTitle"))
    abs_parts = []
    for at in art.findall("Abstract/AbstractText"):
        lab = at.get("Label")
        t = text_of(at)
        abs_parts.append(f"{lab}: {t}" if lab else t)
    abstract = " ".join(abs_parts)
    authors = []
    for a in art.findall("AuthorList/Author"):
        ln, ini, coll = a.findtext("LastName"), a.findtext("Initials"), a.findtext("CollectiveName")
        if ln:
            authors.append(f"{ln} {ini or ''}".strip())
        elif coll:
            authors.append(coll)
    journal = art.findtext("Journal/ISOAbbreviation") or art.findtext("Journal/Title") or ""
    year = art.findtext("Journal/JournalIssue/PubDate/Year") or ""
    if not year:
        md = art.findtext("Journal/JournalIssue/PubDate/MedlineDate") or ""
        year = md[:4]
    if not year:
        year = art.findtext("ArticleDate/Year") or ""
    vol = art.findtext("Journal/JournalIssue/Volume") or ""
    issue = art.findtext("Journal/JournalIssue/Issue") or ""
    pages = art.findtext("Pagination/MedlinePgn") or ""
    doi = ""
    for aid in pa.findall("PubmedData/ArticleIdList/ArticleId"):
        if aid.get("IdType") == "doi":
            doi = aid.text or ""
    pmcid = ""
    for aid in pa.findall("PubmedData/ArticleIdList/ArticleId"):
        if aid.get("IdType") == "pmc":
            pmcid = aid.text or ""
    ptypes = [text_of(p) for p in art.findall("PublicationTypeList/PublicationType")]
    mesh = [text_of(m.find("DescriptorName")) for m in mc.findall("MeshHeadingList/MeshHeading")]
    lang = [l.text for l in art.findall("Language")]
    return dict(pmid=pmid, title=title, abstract=abstract, authors=authors, journal=journal,
                year=year, volume=vol, issue=issue, pages=pages, doi=doi, pmcid=pmcid,
                pub_types=ptypes, mesh=mesh, language=lang)


def efetch_all(webenv, qk, count, batch=200):
    recs = []
    for start in range(0, count, batch):
        for attempt in range(5):
            try:
                r = requests.post(EU + "efetch.fcgi", data=dict(db="pubmed", query_key=qk, WebEnv=webenv,
                                                                retstart=start, retmax=batch, retmode="xml", **TOOL),
                                  timeout=180)
                r.raise_for_status()
                root = ET.fromstring(r.content)
                break
            except Exception as e:  # retry with backoff
                time.sleep(2 ** attempt)
        else:
            raise RuntimeError(f"efetch failed at {start}")
        for pa in root.findall("PubmedArticle"):
            recs.append(parse_article(pa))
        time.sleep(0.4)
    return recs


def to_ris(recs):
    out = []
    for r in recs:
        out.append("TY  - JOUR")
        for a in r["authors"]:
            out.append(f"AU  - {a}")
        out.append(f"TI  - {r['title']}")
        out.append(f"JO  - {r['journal']}")
        out.append(f"PY  - {r['year']}")
        if r["volume"]:
            out.append(f"VL  - {r['volume']}")
        if r["issue"]:
            out.append(f"IS  - {r['issue']}")
        if r["pages"]:
            out.append(f"SP  - {r['pages']}")
        if r["doi"]:
            out.append(f"DO  - {r['doi']}")
        out.append(f"AN  - {r['pmid']}")
        out.append(f"UR  - https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/")
        if r["abstract"]:
            out.append(f"AB  - {r['abstract']}")
        for m in r["mesh"]:
            out.append(f"KW  - {m}")
        out.append("ER  - ")
        out.append("")
    return "\n".join(out)


def main():
    qfile, prefix = sys.argv[1], sys.argv[2]
    term = open(qfile).read().strip()
    res = esearch(term)
    count = int(res["count"])
    recs = efetch_all(res["webenv"], res["querykey"], count)
    log = dict(database="PubMed/MEDLINE (NCBI E-utilities)",
               search_datetime_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               query=term, query_translation=res.get("querytranslation"),
               warnings=res.get("warninglist"), count=count, records_retrieved=len(recs))
    json.dump(log, open(prefix + "_log.json", "w"), indent=2)
    json.dump(recs, open(prefix + ".json", "w"), indent=1)
    with open(prefix + ".csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["pmid", "first_author", "year", "title", "journal", "doi", "pmcid", "pub_types", "abstract"])
        for r in recs:
            w.writerow([r["pmid"], r["authors"][0] if r["authors"] else "", r["year"], r["title"], r["journal"],
                        r["doi"], r["pmcid"], "; ".join(r["pub_types"]), r["abstract"]])
    open(prefix + ".ris", "w").write(to_ris(recs))
    print(json.dumps({k: log[k] for k in ("search_datetime_utc", "count", "records_retrieved")}))


if __name__ == "__main__":
    main()
