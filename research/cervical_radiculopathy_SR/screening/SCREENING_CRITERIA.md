# Title/Abstract Screening Criteria

Review: Surgical management of single-level unilateral cervical radiculopathy. Four arms compared:
ACDF, cervical disc arthroplasty (CDA/ADR/TDR), open or tubular posterior cervical foraminotomy (PCF), and endoscopic posterior cervical foraminotomy/discectomy (uniportal full-endoscopic or unilateral biportal endoscopic, UBE).

Stage: title and abstract only. Rule: when in doubt, do not exclude. Use UNSURE so the full text gets checked.

## Arm definitions

- ACDF: anterior cervical discectomy (or decompression) and fusion, any cage/graft, with or without plate. Also "anterior surgery", "arthrodesis", "fusion" when it clearly means anterior fusion.
- CDA: anterior cervical disc arthroplasty / total disc replacement, any device (Prestige, Mobi-C, ProDisc-C, Bryan, SECURE-C, PCM, M6-C, Simplify, Baguera, Discover, Kineflex|C, etc.).
- PCF_open: open posterior keyhole laminoforaminotomy, with or without discectomy.
- PCF_tubular: tubular retractor / microendoscopic (MED) / MIS posterior foraminotomy.
- Endo_uniportal: full-endoscopic, percutaneous endoscopic, uniportal posterior cervical foraminotomy or discectomy (PECF, PECD, FECF, FPECF).
- Endo_UBE: unilateral biportal endoscopic posterior cervical foraminotomy/discectomy.

NOT one of the arms (wrong intervention): anterior endoscopic or transcorporeal discectomy, anterior foraminotomy without fusion (uncovertebral / Jho procedure), laminoplasty, laminectomy with or without fusion, posterior cervical fusion, hybrid constructs, percutaneous nucleoplasty/laser/ozone/injections, conservative care only.

## INCLUDE (forward to full text)

All must be plausible from the abstract:
1. Adults with cervical radiculopathy (soft disc herniation and/or foraminal stenosis), single-level, or single-level data likely reported separately.
2. Directly compares at least 2 DIFFERENT arms from the list above (ACDF vs CDA, ACDF vs PCF, CDA vs PCF, Endoscopic vs ACDF, Endoscopic vs CDA, Endoscopic vs open/tubular PCF). Or is a formal economic evaluation (cost-effectiveness, cost-utility, Markov model, cost comparison) of at least 2 arms.
3. Reports a clinical, safety (complications/reoperation), radiographic, or economic outcome.
4. Primary study: RCT, prospective or retrospective comparative cohort, propensity-matched or registry/database cohort, or economic evaluation. Secondary analyses or long-term follow-ups of RCTs count.

## UNSURE (forward to full text, with a flag)

- Mixed radiculopathy and myelopathy cohorts, or "symptomatic cervical disc disease" (typical of FDA IDE CDA trials) where radiculopathy cannot be confirmed as separable. Flag MIXED_RAD_MYELO.
- Mixed single-level and multilevel cohorts where a single-level subgroup may exist. Flag MULTILEVEL_MIXED.
- Comparisons WITHIN one posterior arm: open vs tubular PCF, or uniportal vs UBE. Flag WITHIN_ARM_POSTERIOR. These may feed the protocol's posterior-technique subgroup analysis; the PI decides.
- Single-arm prospective endoscopic PCF cohort that might have n >= 30 and >= 12 months follow-up (protocol secondary tier, sensitivity analysis only). Flag SECONDARY_TIER_ENDO.
- Follow-up unclear or short but perioperative or cost outcomes reported. Flag PERIOP_ONLY.
- Anything else where you cannot decide.

## EXCLUDE (assign ONE primary reason code)

- E1 Wrong population: myelopathy-dominant cohort.
- E2 Multilevel only (all patients more than 1 level), or hybrid surgery.
- E3 No comparator arm of interest: single-arm series (except SECONDARY_TIER_ENDO candidates), or comparison of variants within ACDF (plate vs zero-profile, cage types, graft types) or within CDA (device vs device), or vs conservative care only.
- E4 Wrong intervention (see NOT list above), including anterior endoscopic discectomy and laminoplasty.
- E5 Revision surgery, trauma, tumor, infection, OPLL, or deformity cohort.
- E6 Ineligible design: case report, small series (n < 10 per arm), technical note without outcomes, cadaveric/biomechanical/finite element, imaging or anatomy study, survey, narrative review, protocol only, conference abstract.
- E7 Follow-up < 6 months for a clinical-only study with no perioperative/cost focus.
- E8 No relevant outcome (for example, a prediction model, a radiation dose study, a cost of imaging study).
- E9 Non-English full text with no realistic translation route (non-RCT).
- E10 Wrong region (lumbar or thoracic only).

## Output format

One JSON object per line (JSONL), one line per PMID, all PMIDs in the batch, nothing else in the file:

{"pmid": "12345678", "decision": "INCLUDE|UNSURE|EXCLUDE", "reason": "E3 or empty string", "arms": ["ACDF","CDA","PCF_open","PCF_tubular","PCF_unspecified","Endo_uniportal","Endo_UBE","Endo_unspecified"], "comparison": "ACDF vs CDA", "design": "RCT|RCT_followup|prospective_cohort|retrospective_cohort|database_registry|economic|single_arm|other", "pathology": "soft|hard|mixed|not_reported", "flags": ["MIXED_RAD_MYELO"], "trial_or_database": "e.g. FACET, Mobi-C IDE, PearlDiver, TriNetX, NSQIP, or empty", "note": "max 20 words"}

`arms` lists only the study arms that are among the four of interest. Use an empty list if none.
