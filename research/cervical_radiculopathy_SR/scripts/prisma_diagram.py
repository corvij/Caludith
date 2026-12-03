"""Draw an interim PRISMA 2020 flow diagram from the current screening state (300 DPI PNG)."""
import json
import os
from collections import Counter

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
tri = json.load(open(os.path.join(BASE, "screening", "stage0_triage.json")))
ai = json.load(open(os.path.join(BASE, "screening", "ai_screening_decisions.json")))
logp = json.load(open(os.path.join(BASE, "search", "pubmed_protocol_string_log.json")))
logr = json.load(open(os.path.join(BASE, "search", "pubmed_revised_string_log.json")))

st = Counter(o["status"] for o in tri)
rule_reasons = Counter(o["reason"] for o in tri if o["status"] == "RULE_EXCLUDE")
main_ids = {o["pmid"] for o in tri if o["status"] == "REVIEW"}
main = [d for d in ai if d["pmid"] in main_ids]
dec = Counter(d["decision"] for d in main)
exr = Counter(d["reason"] for d in main if d["decision"] == "EXCLUDE")
val = [d for d in ai if d["pmid"] not in main_ids]
val_kept = sum(d["decision"] != "EXCLUDE" for d in val)
total = len(tri)
dupes = logp["records_retrieved"] + logr["records_retrieved"] - total

REASONS = {"E1": "Myelopathy-dominant", "E2": "Multilevel only / hybrid", "E3": "No comparator arm of interest",
           "E4": "Wrong intervention", "E5": "Revision/trauma/tumor/infection/OPLL", "E6": "Ineligible design",
           "E7": "Follow-up < 6 months", "E8": "No relevant outcome", "E9": "Non-English", "E10": "Wrong region"}

fig, ax = plt.subplots(figsize=(11, 13))
ax.set_xlim(0, 110)
ax.set_ylim(0, 130)
ax.axis("off")


def box(x, y, w, h, text, fc="#FFFFFF", fs=8.5, bold=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2", fc=fc, ec="#1F3864", lw=1.2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, wrap=True,
            fontweight="bold" if bold else "normal", family="DejaVu Sans")


def arrow(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color="#1F3864", lw=1.2))


ax.text(55, 127.5, "Interim PRISMA 2020 flow diagram (PubMed only; AI-assisted pre-screen; human dual screening pending)",
        ha="center", fontsize=10, fontweight="bold")
for y, lab in [(108, "Identification"), (72, "Screening"), (20, "Included")]:
    ax.text(1.5, y, lab, rotation=90, fontsize=10, fontweight="bold", color="#1F3864", va="center")

box(6, 110, 46, 13,
    f"Records identified, PubMed/MEDLINE\nsearched {logr['search_datetime_utc'][:10]}\n"
    f"Protocol string: n = {logp['records_retrieved']}\nRevised high-sensitivity string: n = {logr['records_retrieved']}\n"
    f"Embase, CENTRAL, Web of Science: pending")
box(60, 110, 44, 13,
    f"Records removed before screening\nDuplicates across the two strings: n = {dupes}\n"
    f"Ineligible publication type (letters, comments,\nerrata, retractions, videos): n = {st['AUTO_EXCLUDE']}\n"
    f"Reviews/meta-analyses set aside for\ncitation chasing: n = {st['SR_MA']}")
arrow(52, 116.5, 60, 116.5)

box(6, 88, 46, 12,
    f"Unique primary records\nn = {total - st['AUTO_EXCLUDE'] - st['SR_MA']}")
arrow(29, 110, 29, 100.4)
rr = "\n".join(f"{k.replace(' (title)', '').replace(' (single anterior arm only; automated)', ' (ACDF-only or CDA-only)')}: {v}"
               for k, v in rule_reasons.most_common())
box(60, 80, 44, 26, f"Excluded by automated title / single-arm rules\nn = {st['RULE_EXCLUDE']}\n\n{rr}\n\n"
    f"Validation: random 150 re-screened blind;\n{150 - val_kept} of 150 confirmed exclude", fs=7.5)
arrow(52, 94, 60, 94)

box(6, 60, 46, 14, f"Records screened (title/abstract)\nAI pre-screen, single pass\nn = {len(main)}")
arrow(29, 88, 29, 74.4)
er = "\n".join(f"{REASONS[k]}: {v}" for k, v in sorted(exr.items(), key=lambda kv: -kv[1]))
box(60, 44, 44, 30, f"Excluded at title/abstract (AI pre-screen)\nn = {dec['EXCLUDE']}\n\n{er}", fs=7.5)
arrow(52, 67, 60, 67)

box(6, 30, 46, 16, f"Forwarded to full-text review\nn = {dec['INCLUDE'] + dec['UNSURE'] + val_kept}\n"
    f"(AI Include {dec['INCLUDE']}; Unsure {dec['UNSURE'] + val_kept})\n\nFull-text retrieval and dual review: pending",
    fc="#FFF2CC")
arrow(29, 60, 29, 46.4)
box(6, 8, 46, 14, "Studies included in review\nn = pending\n(unique cohorts tracked in Cohort_Overlap)", fc="#E2EFDA")
arrow(29, 30, 29, 22.4)
box(60, 8, 44, 30, "Still to add before submission:\n\nEmbase, CENTRAL, Web of Science records\n"
    "Human dual title/abstract screening + kappa\nFull-text exclusions with one reason each\n"
    "Citation chasing of prior reviews\n(131 relevant SR/MAs listed)\nOverlapping-cohort removals", fc="#F2F2F2", fs=8)

out = os.path.join(BASE, "drafts", "Figure1_PRISMA_interim.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
plt.savefig(out, dpi=300, bbox_inches="tight")
print("saved", out)
