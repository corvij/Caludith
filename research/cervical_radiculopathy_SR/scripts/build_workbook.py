"""Build the locked-structure data extraction workbook for the cervical radiculopathy review.

Reads:   search/union_records.json, screening/stage0_triage.json,
         screening/ai_screening_decisions.json (optional, merged AI decisions)
Writes:  extraction/Cervical_Radiculopathy_SR_Extraction_Workbook.xlsx
"""
import json
import os

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "extraction", "Cervical_Radiculopathy_SR_Extraction_Workbook.xlsx")

HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(bold=True, color="FFFFFF")
SUB_FILL = PatternFill("solid", fgColor="D9E1F2")
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
WRAP = Alignment(wrap_text=True, vertical="top")

LISTS = {
    "Decision": ["Include", "Exclude", "Unsure"],
    "FT_Decision": ["Include", "Exclude", "Awaiting full text"],
    "FT_Reason": [
        "Wrong population: myelopathy",
        "Wrong population: mixed rad/myelo not disaggregated",
        "Multilevel not disaggregated",
        "No comparator arm",
        "Within-arm comparison only",
        "Wrong intervention",
        "Revision/trauma/tumor/infection/OPLL/deformity",
        "Ineligible design",
        "Follow-up < 6 months",
        "No relevant outcome",
        "Overlapping cohort (not primary report)",
        "Non-English, no translation",
        "Full text not retrievable",
    ],
    "Design": ["RCT", "RCT follow-up / secondary analysis", "Prospective comparative cohort",
               "Retrospective comparative cohort", "Propensity-matched cohort", "Database / registry",
               "Economic evaluation (trial-based)", "Economic evaluation (model-based)",
               "Single-arm prospective (secondary tier)"],
    "Arm": ["ACDF", "CDA", "PCF-Open", "PCF-Tubular/MED", "PCF-Unspecified", "Endo-Uniportal",
            "Endo-UBE", "Endo-Unspecified"],
    "Timepoint": ["Short-term (<6 mo)", "Mid-term (6 to <24 mo)", "Long-term (>=24 mo)", "Long-term (>=60 mo)"],
    "PRO": ["VAS-Arm", "VAS-Neck", "NDI", "Odom/MacNab success", "MCID achieved (arm)", "MCID achieved (NDI)",
            "EQ-5D", "SF-36 PCS", "SF-36 MCS", "Return to work", "Satisfaction"],
    "Periop": ["OR time (min)", "EBL (mL)", "Hospital LOS (days)", "Hospital LOS (hours)", "Outpatient/ASC (%)",
               "Return to work (days)"],
    "Complication": ["Total complications", "Dysphagia (transient)", "Dysphagia (persistent >3 mo)",
                     "RLN palsy / hoarseness", "Hematoma", "Esophageal injury", "Durotomy / CSF leak",
                     "SSI / wound infection", "C5 / root palsy", "Pseudarthrosis", "HO grade 3-4", "Subsidence",
                     "Device migration / failure", "Epidural hematoma", "Readmission",
                     "Reoperation: index level", "Reoperation: adjacent level (ASD)",
                     "Reoperation: contralateral", "Reoperation: total (all causes)"],
    "Radiographic": ["C2-7 lordosis (deg)", "Segmental Cobb (deg)", "Segmental ROM (deg)", "C2-7 ROM (deg)",
                     "Progression to kyphosis (%)", "Fusion rate (%)", "HO any grade (%)",
                     "Radiographic ASD (%)", "Disc height (mm)"],
    "Pathology": ["Soft disc", "Hard / foraminal stenosis", "Mixed", "Not reported"],
    "Perspective": ["Hospital", "Payer", "Healthcare system", "Societal", "Not stated"],
    "YN": ["Yes", "No", "Unclear", "NA"],
    "RoB2": ["Low", "Some concerns", "High"],
    "ROBINS": ["Low", "Moderate", "Serious", "Critical", "No information"],
    "CHEERS": ["Reported", "Partially", "Not reported", "NA"],
    "GRADE": ["High", "Moderate", "Low", "Very low"],
    "Downgrade": ["Not serious", "Serious (-1)", "Very serious (-2)"],
    "Measure": ["Mean (SD)", "Median (IQR)", "Median (range)", "Mean (95% CI)", "Mean (SE)", "Events / N", "%"],
}

CHEERS_ITEMS = [
    "1 Title", "2 Abstract", "3 Background and objectives", "4 Health economic analysis plan",
    "5 Study population", "6 Setting and location", "7 Comparators", "8 Perspective", "9 Time horizon",
    "10 Discount rate", "11 Selection of outcomes", "12 Measurement of outcomes", "13 Valuation of outcomes",
    "14 Measurement and valuation of resources and costs", "15 Currency, price date, and conversion",
    "16 Rationale and description of model", "17 Analytics and assumptions", "18 Characterizing heterogeneity",
    "19 Characterizing distributional effects", "20 Characterizing uncertainty",
    "21 Approach to engagement with patients and others", "22 Study parameters", "23 Summary of main results",
    "24 Effect of uncertainty", "25 Effect of engagement with patients and others",
    "26 Study findings, limitations, generalisability", "27 Source of funding", "28 Conflicts of interest",
]

TABS = {
    "Tab1_Study_Metadata": [
        ("Study ID", 16), ("PMID", 11), ("DOI", 22), ("First Author", 16), ("Year", 7), ("Journal", 18),
        ("Title", 50), ("Country / Region", 14), ("Study Design", 24), ("Comparison", 22),
        ("Arms Included", 22), ("Trial name / NCT / Database", 22), ("Cohort Group ID (see Cohort_Overlap)", 14),
        ("Primary report for this cohort? (Y/N)", 12), ("Enrollment Years", 12), ("Funding / COI", 18),
        ("Total N", 9), ("Follow-up (mean/median, months)", 12), ("Follow-up SD / IQR", 12),
        ("Loss to Follow-up (%)", 10), ("Pathology Reported", 16), ("% Radiculopathy (if mixed)", 12),
        ("Single-level data separable? (Y/N)", 12), ("AI screening flags", 22), ("Extractor", 10),
        ("Verifier", 10), ("Notes", 30),
    ],
    "Tab2_Baseline_Pathology": [
        ("Study ID", 16), ("Arm", 16), ("Arm N", 8), ("Age (mean)", 9), ("Age SD", 8), ("Male (%)", 8),
        ("BMI (mean)", 8), ("Smoking (%)", 8), ("Baseline VAS-Arm", 10), ("VAS-Arm SD", 9), ("VAS scale (0-10 / 0-100)", 10),
        ("Baseline VAS-Neck", 10), ("VAS-Neck SD", 9), ("Baseline NDI", 9), ("NDI SD", 8), ("NDI scale (0-50 / 0-100%)", 10),
        ("C4-5 (%)", 7), ("C5-6 (%)", 7), ("C6-7 (%)", 7), ("C7-T1 (%)", 7), ("Other level (%)", 7),
        ("Soft disc (%)", 8), ("Hard / foraminal stenosis (%)", 10), ("Baseline C2-7 Cobb (deg)", 10),
        ("Symptom duration (months)", 10), ("Source (table/page)", 14), ("Notes", 30),
    ],
    "Tab3_Surgical_Technique": [
        ("Study ID", 16), ("Arm", 16), ("Exact Modality Tag", 26), ("ACDF construct (plate / stand-alone / anchored)", 18),
        ("Graft / cage material", 16), ("CDA device brand", 16), ("CDA constraint (constrained / semi / unconstrained)", 16),
        ("PCF: open vs tubular vs MED", 16), ("Endoscope: uniportal vs UBE", 16), ("Endoscope OD / working channel (mm)", 14),
        ("Microscope used (Y/N)", 10), ("Facetectomy % reported", 12), ("Discectomy performed (%)", 12),
        ("Outpatient / ASC (%)", 10), ("Surgeon experience / learning curve noted", 18), ("Source (table/page)", 14),
        ("Notes", 30),
    ],
    "Tab4_Periop_PROs": [
        ("Study ID", 16), ("Arm", 16), ("Outcome", 20), ("Timepoint Category", 18), ("Timepoint (months)", 10),
        ("N analyzed", 9), ("Measure type", 14), ("Mean / Median", 10), ("SD / IQR-low / SE", 10),
        ("IQR-high / range-high", 10), ("Events (dichotomous)", 10), ("Scale / definition", 16),
        ("Between-group effect reported", 18), ("p-value", 8), ("Source (table/figure/page)", 16),
        ("Extractor", 10), ("Verifier", 10), ("Notes", 30),
    ],
    "Tab5_Complications_Reop": [
        ("Study ID", 16), ("Arm", 16), ("Complication / Reoperation", 26), ("Timepoint (months)", 10),
        ("Events (n)", 8), ("N at risk", 8), ("Rate (%) [auto]", 10), ("Definition used by study", 24),
        ("Index level vs adjacent vs contralateral clarified? (Y/N)", 14), ("Source (table/page)", 14),
        ("Extractor", 10), ("Verifier", 10), ("Notes", 30),
    ],
    "Tab6a_Radiographic": [
        ("Study ID", 16), ("Arm", 16), ("Parameter", 22), ("Timepoint (months)", 10), ("N", 8),
        ("Measure type", 14), ("Value (mean / median / %)", 12), ("SD / IQR", 10), ("Classification used (e.g. McAfee HO)", 18),
        ("Source (table/page)", 14), ("Extractor", 10), ("Verifier", 10), ("Notes", 30),
    ],
    "Tab6b_Economic": [
        ("Study ID", 16), ("Arm", 16), ("Country / system", 14), ("Perspective", 14), ("Cost type (charges / costs / reimbursement)", 18),
        ("Time horizon", 12), ("Discount rate (%)", 9), ("Currency", 9), ("Cost year", 9),
        ("Index surgery cost (local)", 12), ("Implant cost (local)", 12), ("Cumulative 2-yr cost (local)", 12),
        ("Cumulative 5-yr cost (local)", 12), ("QALYs", 9), ("ICER (local / QALY)", 12), ("Comparator for ICER", 14),
        ("FX rate to USD (cost year)", 11), ("CPI medical care, cost year", 11), ("CPI medical care, 2026", 11),
        ("Index cost, 2026 USD [auto]", 13), ("Cumulative 5-yr cost, 2026 USD [auto]", 13), ("ICER, 2026 USD [auto]", 13),
        ("Source (table/page)", 14), ("Notes", 30),
    ],
}


def style_header(ws, cols, row=1):
    for i, (name, width) in enumerate(cols, start=1):
        c = ws.cell(row=row, column=i, value=name)
        c.fill, c.font, c.alignment, c.border = HDR_FILL, HDR_FONT, Alignment(wrap_text=True, vertical="center"), BORDER
        ws.column_dimensions[get_column_letter(i)].width = width
    ws.row_dimensions[row].height = 48
    ws.freeze_panes = ws.cell(row=row + 1, column=2)
    ws.auto_filter.ref = f"A{row}:{get_column_letter(len(cols))}{row}"


def add_list_validation(ws, col_idx, list_name, first_row=2, last_row=2000):
    rng = f"Lists!${get_column_letter(list(LISTS).index(list_name) + 1)}$2:${get_column_letter(list(LISTS).index(list_name) + 1)}${len(LISTS[list_name]) + 1}"
    dv = DataValidation(type="list", formula1=f"={rng}", allow_blank=True, showErrorMessage=True,
                        errorTitle="Use the dropdown", error=f"Pick a value from the {list_name} list.")
    ws.add_data_validation(dv)
    col = get_column_letter(col_idx)
    dv.add(f"{col}{first_row}:{col}{last_row}")


def col_of(cols, name):
    return [c[0] for c in cols].index(name) + 1


def load_inputs():
    recs = json.load(open(os.path.join(BASE, "search", "union_records.json")))
    tri = {o["pmid"]: o for o in json.load(open(os.path.join(BASE, "screening", "stage0_triage.json")))}
    ai_path = os.path.join(BASE, "screening", "ai_screening_decisions.json")
    ai = {d["pmid"]: d for d in json.load(open(ai_path))} if os.path.exists(ai_path) else {}
    return recs, tri, ai


def study_id(rec, used):
    au = rec["authors"][0].split()[0] if rec["authors"] else "Anon"
    base = f"{au}{rec['year']}"
    sid, k = base, 0
    while sid in used:
        k += 1
        sid = base + "abcdefghijklmnopqrstuvwxyz"[k - 1]
    used.add(sid)
    return sid


ARM_MAP = {"ACDF": "ACDF", "CDA": "CDA", "PCF_open": "PCF-Open", "PCF_tubular": "PCF-Tubular/MED",
           "PCF_unspecified": "PCF-Unspecified", "Endo_uniportal": "Endo-Uniportal", "Endo_UBE": "Endo-UBE",
           "Endo_unspecified": "Endo-Unspecified"}
DESIGN_MAP = {"RCT": "RCT", "RCT_followup": "RCT follow-up / secondary analysis",
              "prospective_cohort": "Prospective comparative cohort", "retrospective_cohort": "Retrospective comparative cohort",
              "database_registry": "Database / registry", "economic": "Economic evaluation (model-based)",
              "single_arm": "Single-arm prospective (secondary tier)", "other": ""}


def build():
    recs, tri, ai = load_inputs()
    wb = Workbook()

    # README
    ws = wb.active
    ws.title = "README"
    readme = [
        "Cervical Radiculopathy Four-Arm Systematic Review: Data Extraction Workbook",
        "",
        "How to use",
        "1. Screening_Log holds every record from the PubMed searches. Reviewer 1 and Reviewer 2 enter blinded decisions in their own columns. The AI pre-screen columns are a third opinion only and do not replace human dual screening.",
        "2. Do title/abstract screening in Rayyan or Covidence (import search/*.ris). Paste final decisions back into Screening_Log so PRISMA_Counts updates.",
        "3. Tab1 is pre-filled with every record the AI pre-screen marked Include or Unsure. Confirm or remove each row after full-text review.",
        "4. Tabs 2, 3, 6b: one row per study arm. Tabs 4, 5, 6a: one row per study arm per outcome per timepoint (long format, ready for R metafor/netmeta).",
        "5. Every number must have a Source cell (table, figure, or page) so the verifier can check it against the PDF.",
        "6. Cohort_Overlap: give every distinct patient cohort a Group ID (for example IDE-MobiC-1L, FACET, PearlDiver-2010-2020). Only one report per Group ID feeds each pooled analysis.",
        "7. Columns marked [auto] are formulas. Do not type over them.",
        "8. Costs: enter local currency, cost year, FX rate to USD for that year, and CPI medical care index values. The 2026 USD columns calculate automatically.",
        "",
        "Timepoint windows (protocol Step 1): Short-term < 6 months; Mid-term 6 to < 24 months; Long-term >= 24 months; extra sub-extraction for >= 60 months.",
        "VAS: record the native scale in the Scale column; convert to 0-100 at analysis, not at extraction.",
        "Medians/IQR: extract as reported. Conversion to mean/SD (Wan or Luo methods) happens at analysis.",
        "",
        "Arm codes: ACDF | CDA | PCF-Open | PCF-Tubular/MED | PCF-Unspecified | Endo-Uniportal | Endo-UBE | Endo-Unspecified",
    ]
    for i, line in enumerate(readme, start=1):
        c = ws.cell(row=i, column=1, value=line)
        c.alignment = Alignment(wrap_text=True)
        if i in (1, 3):
            c.font = Font(bold=True, size=14 if i == 1 else 12)
    ws.column_dimensions["A"].width = 130

    # Lists sheet (hidden dropdown source)
    wl = wb.create_sheet("Lists")
    for j, (name, vals) in enumerate(LISTS.items(), start=1):
        wl.cell(row=1, column=j, value=name).font = Font(bold=True)
        for i, v in enumerate(vals, start=2):
            wl.cell(row=i, column=j, value=v)
    wl.sheet_state = "hidden"

    # Screening log
    sl_cols = [("PMID", 11), ("First Author", 16), ("Year", 7), ("Title", 60), ("Journal", 18), ("DOI", 20),
               ("Found by protocol string", 10), ("Found by revised string", 10), ("Stage 0 status", 14),
               ("Stage 0 reason", 30), ("AI decision", 10), ("AI reason", 8), ("AI comparison", 18), ("AI design", 16),
               ("AI flags", 22), ("AI note", 30), ("Reviewer 1 (T/A)", 11), ("Reviewer 2 (T/A)", 11),
               ("Conflict [auto]", 9), ("Final T/A decision", 11), ("Full-text decision", 13),
               ("Full-text exclusion reason", 28), ("Notes", 30)]
    ws = wb.create_sheet("Screening_Log")
    style_header(ws, sl_cols)
    order = {"REVIEW": 0, "RULE_EXCLUDE": 2, "SR_MA": 3, "AUTO_EXCLUDE": 4}
    ai_rank = {"INCLUDE": 0, "UNSURE": 1, "EXCLUDE": 2}

    def sort_key(r):
        d = ai.get(r["pmid"], {})
        return (ai_rank.get(d.get("decision"), 3), order.get(tri[r["pmid"]]["status"], 5), r["year"])

    for i, r in enumerate(sorted(recs, key=sort_key), start=2):
        t, d = tri[r["pmid"]], ai.get(r["pmid"], {})
        row = [r["pmid"], r["authors"][0] if r["authors"] else "", r["year"], r["title"], r["journal"], r["doi"],
               "Y" if r.get("source_protocol") else "N", "Y" if r.get("source_revised") else "N",
               t["status"], t["reason"], d.get("decision", ""), d.get("reason", ""), d.get("comparison", ""),
               d.get("design", ""), "; ".join(d.get("flags", [])), d.get("note", ""), "", "",
               f'=IF(OR(Q{i}="",R{i}=""),"",IF(Q{i}=R{i},"","CONFLICT"))', "", "", "", ""]
        for j, v in enumerate(row, start=1):
            ws.cell(row=i, column=j, value=v)
        ws.cell(row=i, column=1).hyperlink = f"https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"
    n_sl = len(recs) + 1
    for name in ("Reviewer 1 (T/A)", "Reviewer 2 (T/A)", "Final T/A decision"):
        add_list_validation(ws, col_of(sl_cols, name), "Decision", last_row=n_sl)
    add_list_validation(ws, col_of(sl_cols, "Full-text decision"), "FT_Decision", last_row=n_sl)
    add_list_validation(ws, col_of(sl_cols, "Full-text exclusion reason"), "FT_Reason", last_row=n_sl)

    # Extraction tabs
    sheets = {}
    for name, cols in TABS.items():
        w = wb.create_sheet(name)
        style_header(w, cols)
        sheets[name] = w
        if "Arm" in [c[0] for c in cols]:
            add_list_validation(w, col_of(cols, "Arm"), "Arm")
    add_list_validation(sheets["Tab1_Study_Metadata"], col_of(TABS["Tab1_Study_Metadata"], "Study Design"), "Design")
    add_list_validation(sheets["Tab1_Study_Metadata"], col_of(TABS["Tab1_Study_Metadata"], "Pathology Reported"), "Pathology")
    add_list_validation(sheets["Tab4_Periop_PROs"], col_of(TABS["Tab4_Periop_PROs"], "Timepoint Category"), "Timepoint")
    add_list_validation(sheets["Tab4_Periop_PROs"], col_of(TABS["Tab4_Periop_PROs"], "Measure type"), "Measure")
    add_list_validation(sheets["Tab5_Complications_Reop"], col_of(TABS["Tab5_Complications_Reop"], "Complication / Reoperation"), "Complication")
    add_list_validation(sheets["Tab6a_Radiographic"], col_of(TABS["Tab6a_Radiographic"], "Parameter"), "Radiographic")
    add_list_validation(sheets["Tab6a_Radiographic"], col_of(TABS["Tab6a_Radiographic"], "Measure type"), "Measure")
    add_list_validation(sheets["Tab6b_Economic"], col_of(TABS["Tab6b_Economic"], "Perspective"), "Perspective")
    # Tab4 outcome list = PROs + periop combined
    LISTS_COMBINED = LISTS["PRO"] + LISTS["Periop"]
    wl.cell(row=1, column=len(LISTS) + 1, value="Outcome_All").font = Font(bold=True)
    for i, v in enumerate(LISTS_COMBINED, start=2):
        wl.cell(row=i, column=len(LISTS) + 1, value=v)
    c = get_column_letter(len(LISTS) + 1)
    dv = DataValidation(type="list", formula1=f"=Lists!${c}$2:${c}${len(LISTS_COMBINED) + 1}", allow_blank=True)
    sheets["Tab4_Periop_PROs"].add_data_validation(dv)
    oc = get_column_letter(col_of(TABS["Tab4_Periop_PROs"], "Outcome"))
    dv.add(f"{oc}2:{oc}2000")

    # Formulas: complication rate, inflation adjustment
    t5 = sheets["Tab5_Complications_Reop"]
    for r in range(2, 1001):
        t5.cell(row=r, column=7, value=f'=IF(OR(E{r}="",F{r}="",F{r}=0),"",ROUND(E{r}/F{r}*100,2))')
    t6 = sheets["Tab6b_Economic"]
    for r in range(2, 501):
        # index cost (J), cum 5y (M), ICER (O), FX (Q), CPI cost yr (R), CPI 2026 (S)
        t6.cell(row=r, column=20, value=f'=IF(OR(J{r}="",Q{r}="",R{r}="",S{r}=""),"",ROUND(J{r}*Q{r}*S{r}/R{r},0))')
        t6.cell(row=r, column=21, value=f'=IF(OR(M{r}="",Q{r}="",R{r}="",S{r}=""),"",ROUND(M{r}*Q{r}*S{r}/R{r},0))')
        t6.cell(row=r, column=22, value=f'=IF(OR(O{r}="",Q{r}="",R{r}="",S{r}=""),"",ROUND(O{r}*Q{r}*S{r}/R{r},0))')

    # Pre-populate Tab1 with AI Include/Unsure candidates
    t1 = sheets["Tab1_Study_Metadata"]
    cols1 = [c[0] for c in TABS["Tab1_Study_Metadata"]]
    used = set()
    cand = [r for r in recs if ai.get(r["pmid"], {}).get("decision") in ("INCLUDE", "UNSURE")]
    cand.sort(key=lambda r: (ai[r["pmid"]]["decision"] != "INCLUDE", ai[r["pmid"]].get("comparison", ""), r["year"]))
    inc_fill = PatternFill("solid", fgColor="E2EFDA")
    uns_fill = PatternFill("solid", fgColor="FFF2CC")
    for i, r in enumerate(cand, start=2):
        d = ai[r["pmid"]]
        vals = {
            "Study ID": study_id(r, used), "PMID": r["pmid"], "DOI": r["doi"],
            "First Author": r["authors"][0] if r["authors"] else "", "Year": r["year"], "Journal": r["journal"],
            "Title": r["title"], "Study Design": DESIGN_MAP.get(d.get("design", ""), ""),
            "Comparison": d.get("comparison", ""),
            "Arms Included": ", ".join(ARM_MAP.get(a, a) for a in d.get("arms", [])),
            "Trial name / NCT / Database": d.get("trial_or_database", ""),
            "Pathology Reported": {"soft": "Soft disc", "hard": "Hard / foraminal stenosis", "mixed": "Mixed",
                                   "not_reported": "Not reported"}.get(d.get("pathology", ""), ""),
            "AI screening flags": f"AI {d['decision']}; " + "; ".join(d.get("flags", [])),
        }
        for k, v in vals.items():
            t1.cell(row=i, column=cols1.index(k) + 1, value=v)
        fill = inc_fill if d["decision"] == "INCLUDE" else uns_fill
        for j in range(1, 8):
            t1.cell(row=i, column=j).fill = fill

    # Cohort overlap tracker
    co_cols = [("Cohort Group ID", 18), ("Trial name / NCT / Database", 24), ("Enrollment years", 12),
               ("Institutions / countries", 22), ("Study IDs reporting this cohort", 36),
               ("Primary report for long-term outcomes", 16), ("Reports used for earlier timepoints only", 24),
               ("Notes", 30)]
    w = wb.create_sheet("Cohort_Overlap")
    style_header(w, co_cols)
    known = [
        ("FACET", "FACET RCT (NTR5536), Netherlands", "2016-2020", "9 Dutch hospitals", "Broekema 2023 (1-yr); Simoes de Souza 2024 (2-yr); Broekema 2024 (cost); Simoes de Souza 2023 (neck pain); Simoes de Souza 2025 (parallel cohort)", "", "", "Same 265 randomized patients across reports"),
        ("IDE-MobiC-1L", "Mobi-C FDA IDE, single-level", "", "US multicenter", "", "", "", "Separate the 1-level and 2-level IDE arms"),
        ("IDE-Prestige-ST", "Prestige ST FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-Bryan", "Bryan FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-ProDiscC", "ProDisc-C FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-SecureC", "SECURE-C FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-PCM", "PCM FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-M6C", "M6-C FDA IDE", "", "US multicenter", "", "", "", ""),
        ("IDE-Simplify", "Simplify Disc FDA IDE", "", "US multicenter", "", "", "", ""),
        ("DB-PearlDiver", "PearlDiver", "", "US claims", "", "", "", "Overlapping years across papers = overlapping patients"),
        ("DB-TriNetX", "TriNetX", "", "US EHR network", "", "", "", ""),
        ("DB-MarketScan", "MarketScan", "", "US claims", "", "", "", ""),
        ("DB-NSQIP", "ACS-NSQIP", "", "US registry (30-day)", "", "", "", "30-day outcomes only"),
        ("DB-SwedeSpine", "Swespine", "", "Sweden", "", "", "", ""),
        ("DB-QOD", "Quality Outcomes Database", "", "US registry", "", "", "", ""),
    ]
    for i, row in enumerate(known, start=2):
        for j, v in enumerate(row, start=1):
            w.cell(row=i, column=j, value=v)

    # RoB 2
    rob2 = [("Study ID", 16), ("Outcome assessed", 18), ("D1 Randomization process", 14),
            ("D2 Deviations from intended interventions", 16), ("D3 Missing outcome data", 14),
            ("D4 Measurement of the outcome", 14), ("D5 Selection of the reported result", 14),
            ("Overall", 12), ("Assessor 1", 10), ("Assessor 2", 10), ("Support for judgement", 40)]
    w = wb.create_sheet("RoB2_RCTs")
    style_header(w, rob2)
    for k in range(3, 9):
        add_list_validation(w, k, "RoB2")

    robins = [("Study ID", 16), ("Outcome assessed", 18), ("D1 Confounding", 12), ("D2 Selection of participants", 12),
              ("D3 Classification of interventions", 12), ("D4 Deviations from intended interventions", 12),
              ("D5 Missing data", 12), ("D6 Measurement of outcomes", 12), ("D7 Selection of reported result", 12),
              ("Overall", 12), ("Confounding by indication addressed? (pathology, alignment, disc height)", 22),
              ("Assessor 1", 10), ("Assessor 2", 10), ("Support for judgement", 40)]
    w = wb.create_sheet("ROBINS-I_NRS")
    style_header(w, robins)
    for k in range(3, 11):
        add_list_validation(w, k, "ROBINS")
    add_list_validation(w, 11, "YN")

    w = wb.create_sheet("CHEERS2022_Economic")
    ch_cols = [("CHEERS 2022 item", 48)] + [(f"Study {k} (enter Study ID in row 2)", 16) for k in range(1, 16)]
    style_header(w, ch_cols)
    w.cell(row=2, column=1, value="Study ID ->").font = Font(bold=True)
    for k in range(2, 17):
        w.cell(row=2, column=k).fill = SUB_FILL
    for i, item in enumerate(CHEERS_ITEMS, start=3):
        w.cell(row=i, column=1, value=item)
    last = 2 + len(CHEERS_ITEMS)
    for k in range(2, 17):
        w.cell(row=last + 1, column=k, value=f'=IF({get_column_letter(k)}2="","",COUNTIF({get_column_letter(k)}3:{get_column_letter(k)}{last},"Reported")+0.5*COUNTIF({get_column_letter(k)}3:{get_column_letter(k)}{last},"Partially"))')
    w.cell(row=last + 1, column=1, value="Score (Reported = 1, Partially = 0.5) [auto]").font = Font(bold=True)
    dv = DataValidation(type="list", formula1=f"=Lists!${get_column_letter(list(LISTS).index('CHEERS') + 1)}$2:${get_column_letter(list(LISTS).index('CHEERS') + 1)}$5", allow_blank=True)
    w.add_data_validation(dv)
    dv.add(f"B3:P{last}")

    # GRADE summary of findings
    gr = [("Outcome", 22), ("Comparison", 20), ("Timepoint", 14), ("No. studies", 9), ("No. patients", 10),
          ("Design of contributing studies", 18), ("Risk of bias", 14), ("Inconsistency", 14), ("Indirectness", 14),
          ("Imprecision", 14), ("Publication bias", 14), ("Effect estimate (95% CI)", 20), ("Certainty", 12), ("Footnotes", 40)]
    w = wb.create_sheet("GRADE_SoF")
    style_header(w, gr)
    for k in range(7, 12):
        add_list_validation(w, k, "Downgrade")
    add_list_validation(w, 13, "GRADE")
    prim = [("VAS-Arm", "ACDF vs CDA"), ("VAS-Arm", "ACDF vs PCF (open/tubular)"), ("VAS-Arm", "ACDF vs Endoscopic PCF"),
            ("VAS-Arm", "Endoscopic vs open/tubular PCF"), ("NDI", "ACDF vs CDA"), ("NDI", "ACDF vs PCF (open/tubular)"),
            ("NDI", "ACDF vs Endoscopic PCF"), ("Index-level reoperation", "ACDF vs PCF (open/tubular)"),
            ("Index-level reoperation", "ACDF vs CDA"), ("Adjacent-level reoperation", "ACDF vs CDA"),
            ("Adjacent-level reoperation", "ACDF vs PCF (open/tubular)"), ("Overall complications", "All pairwise")]
    for i, (o, c) in enumerate(prim, start=2):
        w.cell(row=i, column=1, value=o)
        w.cell(row=i, column=2, value=c)

    # PRISMA counts (formulas referencing Screening_Log)
    w = wb.create_sheet("PRISMA_Counts")
    w.column_dimensions["A"].width = 70
    w.column_dimensions["B"].width = 14
    w.column_dimensions["C"].width = 50
    sl = "Screening_Log"
    rows = [
        ("IDENTIFICATION", None, None),
        ("Records from PubMed (protocol string)", f'=COUNTIF({sl}!G:G,"Y")', "Exact search date in search/*_log.json"),
        ("Records from PubMed (revised string)", f'=COUNTIF({sl}!H:H,"Y")', ""),
        ("Records from Embase", "", "Pending: needs institutional access"),
        ("Records from Cochrane CENTRAL", "", "Pending"),
        ("Records from Web of Science", "", "Pending"),
        ("Unique PubMed records after deduplication", f"=COUNTA({sl}!A:A)-1", ""),
        ("SCREENING", None, None),
        ("Removed before screening: ineligible publication type (automated)", f'=COUNTIF({sl}!I:I,"AUTO_EXCLUDE")', ""),
        ("Reviews / meta-analyses set aside for citation chasing", f'=COUNTIF({sl}!I:I,"SR_MA")', ""),
        ("Excluded by automated title / single-arm rules", f'=COUNTIF({sl}!I:I,"RULE_EXCLUDE")', "Report as automation-assisted exclusion"),
        ("Records screened by title/abstract", f'=COUNTIF({sl}!I:I,"REVIEW")', ""),
        ("AI pre-screen: Include", f'=COUNTIF({sl}!K:K,"INCLUDE")', "Includes validation-sample records"),
        ("AI pre-screen: Unsure", f'=COUNTIF({sl}!K:K,"UNSURE")', ""),
        ("AI pre-screen: Exclude", f'=COUNTIF({sl}!K:K,"EXCLUDE")', ""),
        ("Human final T/A: Include", f'=COUNTIF({sl}!T:T,"Include")', "Fill after dual human screening"),
        ("Human T/A conflicts", f'=COUNTIF({sl}!S:S,"CONFLICT")', "Resolve and report kappa"),
        ("ELIGIBILITY", None, None),
        ("Full texts assessed", f'=COUNTIF({sl}!U:U,"Include")+COUNTIF({sl}!U:U,"Exclude")', ""),
        ("Full texts excluded", f'=COUNTIF({sl}!U:U,"Exclude")', "Itemize reasons below"),
    ]
    for reason in LISTS["FT_Reason"]:
        rows.append((f"   Excluded: {reason}", f'=COUNTIF({sl}!V:V,"{reason}")', ""))
    rows += [("INCLUDED", None, None), ("Studies included in review", f'=COUNTIF({sl}!U:U,"Include")', "")]
    for i, (a, b, c) in enumerate(rows, start=1):
        w.cell(row=i, column=1, value=a)
        if b is None:
            w.cell(row=i, column=1).font = Font(bold=True)
            w.cell(row=i, column=1).fill = SUB_FILL
        else:
            w.cell(row=i, column=2, value=b)
            w.cell(row=i, column=3, value=c)

    # Kappa calculator
    w = wb.create_sheet("Kappa")
    w.column_dimensions["A"].width = 52
    w.column_dimensions["B"].width = 14
    k_rows = [
        ("Cohen's kappa, title/abstract stage (Include vs not)", None),
        ("Both Include", f'=COUNTIFS({sl}!$Q$2:$Q$5000,"Include",{sl}!$R$2:$R$5000,"Include")'),
        ("R1 Include, R2 Exclude/Unsure", f'=COUNTIFS({sl}!$Q$2:$Q$5000,"Include",{sl}!$R$2:$R$5000,"<>Include",{sl}!$R$2:$R$5000,"<>")'),
        ("R1 Exclude/Unsure, R2 Include", f'=COUNTIFS({sl}!$Q$2:$Q$5000,"<>Include",{sl}!$Q$2:$Q$5000,"<>",{sl}!$R$2:$R$5000,"Include")'),
        ("Both not Include", f'=COUNTIFS({sl}!$Q$2:$Q$5000,"<>Include",{sl}!$Q$2:$Q$5000,"<>",{sl}!$R$2:$R$5000,"<>Include",{sl}!$R$2:$R$5000,"<>")'),
        ("Total screened by both", "=SUM(B2:B5)"),
        ("Observed agreement (Po)", '=IF(B6=0,"",(B2+B5)/B6)'),
        ("Expected agreement (Pe)", '=IF(B6=0,"",((B2+B3)*(B2+B4)+(B4+B5)*(B3+B5))/B6^2)'),
        ("Kappa", '=IF(OR(B6=0,B8=1),"",ROUND((B7-B8)/(1-B8),3))'),
        ("Target per protocol", "> 0.80"),
    ]
    for i, (a, b) in enumerate(k_rows, start=1):
        w.cell(row=i, column=1, value=a)
        if b is None:
            w.cell(row=i, column=1).font = Font(bold=True)
        else:
            w.cell(row=i, column=2, value=b)

    # Citation chasing list (prior SR/MAs)
    cc_cols = [("PMID", 11), ("First Author", 16), ("Year", 7), ("Journal", 18), ("Title", 70), ("DOI", 22),
               ("Assigned to", 12), ("Reference list checked (Y/N)", 12), ("Forward citations checked (Y/N)", 12),
               ("New records found", 10), ("Notes", 30)]
    w = wb.create_sheet("Citation_Chasing")
    style_header(w, cc_cols)
    cc_path = os.path.join(BASE, "screening", "sr_ma_for_citation_chasing.json")
    if os.path.exists(cc_path):
        for i, r in enumerate(json.load(open(cc_path)), start=2):
            for j, k in enumerate(["pmid", "first_author", "year", "journal", "title", "doi"], start=1):
                w.cell(row=i, column=j, value=r[k])
            w.cell(row=i, column=1).hyperlink = f"https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"
    add_list_validation(w, 8, "YN")
    add_list_validation(w, 9, "YN")

    # Order sheets
    desired = ["README", "Screening_Log", "PRISMA_Counts", "Kappa", "Cohort_Overlap"] + list(TABS) + \
              ["RoB2_RCTs", "ROBINS-I_NRS", "CHEERS2022_Economic", "GRADE_SoF", "Citation_Chasing", "Lists"]
    wb._sheets = [wb[n] for n in desired]
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    wb.save(OUT)
    print("saved", OUT, "candidates in Tab1:", len(cand))


if __name__ == "__main__":
    build()
