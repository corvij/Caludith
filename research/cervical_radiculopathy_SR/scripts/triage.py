"""Automated stage-0 triage of title/abstract records.

Sorts every record into one of:
  AUTO_EXCLUDE   publication type that can never be included (letter, comment, erratum, etc.)
                 or non-English with no English abstract
  SR_MA          systematic review / meta-analysis / narrative review (excluded as primary
                 evidence but kept as a list for backward citation chasing per protocol Step 3)
  REVIEW         everything else; goes to title/abstract screening

Also tags which surgical arms are mentioned so screeners can see them at a glance.
"""
import json
import re
import sys

ARM_PATTERNS = {
    "ACDF": r"\bACDF\b|anterior cervical (discectomy|diskectomy|decompression)|anterior (discectomy|diskectomy)|interbody fusion|anterior (cervical )?fusion|arthrodesis|\bfusion\b",
    "CDA": r"arthroplast|disc replacement|disk replacement|\bTDR\b|\bCDA\b|\bCDR\b|\bADR\b|artificial (disc|disk)|disc prosthes|disk prosthes|Prestige|Mobi-C|ProDisc|Bryan|SECURE-C|M6-C|Kineflex|\bPCM\b|Discover|Baguera|Simplify|motion[- ]preserv|non-?fusion",
    "PCF_open_tubular": r"foraminotom|laminoforaminotom|keyhole|tubular|microendoscop|\bMED\b|\bPCF\b|\bMIS-PCF\b|posterior (cervical )?(discectomy|diskectomy|decompression|surgery|approach)",
    "Endoscopic": r"endoscop|biportal|\bUBE\b|\bPECD\b|\bPECF\b|\bFECF\b|\bFPECF\b|full-endo|uniportal",
}
ARM_RE = {k: re.compile(v, re.I) for k, v in ARM_PATTERNS.items()}

EXCL_PTYPES = {"Comment", "Letter", "Editorial", "Erratum", "Published Erratum", "Retraction of Publication",
               "Retracted Publication", "News", "Biography", "Historical Article", "Interview", "Congress",
               "Expression of Concern", "Video-Audio Media", "Corrected and Republished Article"}
REVIEW_PTYPES = {"Review", "Systematic Review", "Meta-Analysis", "Scoping Review"}
TITLE_EXCL = re.compile(r"^(re:|reply|response to|letter to the editor|comment on|comments on|corrigendum|erratum|correction to)", re.I)
SR_TITLE = re.compile(r"systematic review|meta-analys|meta analys|network meta|umbrella review|scoping review|literature review|a review\b|review of the literature", re.I)


def triage(r):
    text = f"{r['title']} {r['abstract']}"
    arms = [k for k, rx in ARM_RE.items() if rx.search(text)]
    ptypes = set(r["pub_types"])
    hard = ptypes & (EXCL_PTYPES - {"Comment", "Video-Audio Media", "Corrected and Republished Article"})
    if hard:
        return "AUTO_EXCLUDE", "Ineligible publication type: " + ", ".join(sorted(hard)), arms
    if TITLE_EXCL.search(r["title"]) or re.match(r"commentary", r["title"], re.I):
        return "AUTO_EXCLUDE", "Ineligible publication type: letter/comment/correction", arms
    if "Video-Audio Media" in ptypes and re.search(r"video", r["title"], re.I):
        return "AUTO_EXCLUDE", "Ineligible publication type: operative video", arms
    if "Comment" in ptypes and "Journal Article" not in ptypes:
        return "AUTO_EXCLUDE", "Ineligible publication type: Comment", arms
    if "Retracted Publication" in ptypes:
        return "AUTO_EXCLUDE", "Retracted publication", arms
    if not r["abstract"] and "eng" not in r["language"]:
        return "AUTO_EXCLUDE", "Non-English, no English abstract", arms
    if ptypes & REVIEW_PTYPES or SR_TITLE.search(r["title"]):
        return "SR_MA", "Review / meta-analysis (not primary evidence; use for citation chasing)", arms
    return "REVIEW", "", arms


def main():
    recs = json.load(open(sys.argv[1]))
    out = []
    for r in recs:
        status, reason, arms = triage(r)
        out.append(dict(pmid=r["pmid"], status=status, reason=reason, arms_mentioned=arms))
    json.dump(out, open(sys.argv[2], "w"), indent=1)
    from collections import Counter
    print(Counter(o["status"] for o in out))
    rv = [o for o in out if o["status"] == "REVIEW"]
    print("REVIEW by number of arms mentioned:", Counter(len(o["arms_mentioned"]) for o in rv))


if __name__ == "__main__":
    main()


# ---- Stage 0b: high-specificity title rules and single-arm rule (applied to REVIEW records) ----
TITLE_RULES = [
    ("Wrong population: myelopathy (title)", lambda t: re.search(r"myelopath", t, re.I) and not re.search(r"radicul|brachialgia", t, re.I)),
    ("Wrong population: OPLL (title)", lambda t: re.search(r"\bOPLL\b|ossification of (the )?posterior longitudinal", t, re.I)),
    ("Wrong population: trauma/fracture (title)", lambda t: re.search(r"trauma|fracture|dislocation|spinal cord injury", t, re.I)),
    ("Wrong population: tumor/infection (title)", lambda t: re.search(r"tumou?r|metasta|neoplas|infection|spondylodiscitis|osteomyelitis|abscess", t, re.I) and not re.search(r"surgical site infection|wound infection", t, re.I)),
    ("Multilevel / hybrid not single-level (title)", lambda t: re.search(r"multi-?level|multisegment|two-level|2-level|three-level|3-level|four-level|contiguous|hybrid|noncontiguous|skip", t, re.I) and not re.search(r"single-level|one-level|1-level|single level|one level", t, re.I)),
    ("Wrong region: lumbar/thoracic only (title)", lambda t: re.search(r"lumbar|thoracic|lumbosacral", t, re.I) and not re.search(r"cervical", t, re.I)),
    ("Ineligible design: cadaveric/biomechanical/finite element (title)", lambda t: re.search(r"cadaver|biomechanic|finite element|in vitro|ex vivo|sawbones", t, re.I)),
    ("Wrong population: revision surgery (title)", lambda t: re.search(r"\brevision\b|after failed|reoperation for|pseudarthrosis repair", t, re.I) and not re.search(r"versus|vs\.?|compar", t, re.I)),
]


def stage0b(rec, tri):
    """Returns (status, reason). Only called for status REVIEW."""
    for reason, fn in TITLE_RULES:
        if fn(rec["title"]):
            return "RULE_EXCLUDE", reason
    arms = tri["arms_mentioned"]
    if arms in (["ACDF"], ["CDA"]):
        return "RULE_EXCLUDE", "No comparator arm of interest (single anterior arm only; automated)"
    return "REVIEW", ""


def run_stage0b(recs_path, tri_path, out_path, seed=20261203, n_validate=150):
    import random
    recs = {r["pmid"]: r for r in json.load(open(recs_path))}
    tri = json.load(open(tri_path))
    for o in tri:
        if o["status"] == "REVIEW":
            o["status"], o["reason"] = stage0b(recs[o["pmid"]], o)
    rule = [o for o in tri if o["status"] == "RULE_EXCLUDE"]
    rnd = random.Random(seed)
    val = set(o["pmid"] for o in rnd.sample(rule, min(n_validate, len(rule))))
    for o in tri:
        o["validation_sample"] = o["pmid"] in val
    json.dump(tri, open(out_path, "w"), indent=1)
    from collections import Counter
    print(Counter(o["status"] for o in tri))
    print(Counter(o["reason"] for o in rule))
