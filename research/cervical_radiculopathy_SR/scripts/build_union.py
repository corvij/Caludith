"""Merge the protocol-string and revised-string PubMed exports into one deduplicated record set."""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = json.load(open(os.path.join(BASE, "search", "pubmed_protocol_string.json")))
v = json.load(open(os.path.join(BASE, "search", "pubmed_revised_string.json")))
P = {r["pmid"] for r in p}
V = {r["pmid"] for r in v}
union = v + [r for r in p if r["pmid"] not in V]
for r in union:
    r["source_protocol"] = r["pmid"] in P
    r["source_revised"] = r["pmid"] in V
json.dump(union, open(os.path.join(BASE, "search", "union_records.json"), "w"), indent=1)
print(f"protocol {len(P)}, revised {len(V)}, overlap {len(P & V)}, union {len(union)}")
