---
title: "Methods (Draft)"
subtitle: "Ordered by PRISMA 2020 items. Text in [brackets] is a placeholder."
---

# Protocol and registration

This review followed the Preferred Reporting Items for Systematic Reviews and Meta-Analyses (PRISMA) 2020 statement. The protocol was registered prospectively on PROSPERO ([CRD42026XXXXXX]) before formal screening and data extraction began. [Deviations from the registered protocol are listed in Supplementary Table SX.]

# Eligibility criteria

We included studies of adults (18 years or older) who underwent primary surgery for single-level cervical radiculopathy caused by soft disc herniation or degenerative bony foraminal stenosis. Studies had to compare at least two of four procedures: anterior cervical discectomy and fusion (ACDF), cervical disc arthroplasty (CDA), open or tubular posterior cervical foraminotomy (PCF), and endoscopic posterior cervical foraminotomy (uniportal full-endoscopic or unilateral biportal endoscopic). Formal economic evaluations comparing at least two of these procedures were also eligible. Eligible designs were randomized controlled trials, prospective and retrospective comparative cohort studies including propensity-matched and administrative database studies, and economic evaluations. Studies had to report at least one clinical, safety, radiographic, or economic outcome, with a mean or median clinical follow-up of at least 6 months (perioperative and economic studies were analyzed separately).

Cohorts with both radiculopathy and myelopathy were included when radiculopathy was the indication in at least [80]% of patients or when radiculopathy results were reported separately. We excluded myelopathy-dominant cohorts; multilevel surgery without separate single-level results; revision surgery; trauma, tumor, infection, ossification of the posterior longitudinal ligament, or deformity cohorts; arms treated with anterior discectomy without fusion; and case reports, series with fewer than 10 patients per arm, technical notes, cadaveric and biomechanical studies, conference abstracts, letters, and editorials. Studies comparing techniques within the posterior approach (open vs tubular, uniportal vs biportal endoscopic) were used only in the posterior-technique subgroup analysis.

# Information sources

We searched PubMed/MEDLINE, Embase, the Cochrane Central Register of Controlled Trials, and Web of Science Core Collection from inception to [date]. PubMed was first searched on 2 December 2026 (UTC). We also searched ClinicalTrials.gov and the WHO International Clinical Trials Registry Platform, and screened the reference lists and citing articles of included studies and of [n] relevant systematic reviews.

# Search strategy

The search combined terms for the cervical spine, radiculopathy or disc herniation or foraminal stenosis, and each of the four procedures, using both "disc" and "disk" spellings and controlled vocabulary (MeSH, Emtree). A medical librarian [name] reviewed the strategy. Sensitivity was checked against a set of [n] known eligible studies identified independently of the search. Full strategies for every database are in Supplementary Table S1.

# Selection process

Records were deduplicated in [EndNote/Zotero] and screened in [Covidence/Rayyan]. Before human screening, pre-specified rules removed records with ineligible publication types and records whose titles indicated an ineligible population or design, or whose abstracts mentioned only one anterior procedure. A random sample of 150 rule-excluded records was re-screened blind; 149 were confirmed as ineligible and the remaining record was ineligible on full assessment [confirm]. A large language model (Claude, Anthropic) applied the eligibility criteria to the remaining titles and abstracts as a non-binding additional reviewer.

Two reviewers ([initials], [initials]) then independently screened all titles and abstracts, blinded to each other's decisions, after a calibration exercise on the first 50 records. Full texts of potentially eligible records were assessed independently by the same two reviewers, and one primary reason was recorded for each exclusion. Disagreements were resolved by discussion or by a third reviewer ([initials]). Agreement was measured with Cohen's kappa ([title/abstract kappa]; [full-text kappa]).

# Data collection process

Two reviewers extracted data independently into a piloted Excel workbook [or: one reviewer extracted and a second verified every value against the source]. Each value was linked to its source table, figure, or page. Discrepancies were resolved by consensus. We contacted [n] corresponding authors for missing data and received [n] replies.

Overlapping cohorts were identified by trial registration number, device trial name, database name, institution, and enrollment period. Each cohort contributed once per analysis: the report with the longest follow-up was used for long-term outcomes, and earlier reports were used only for earlier timepoints. Administrative database studies covering overlapping years of the same database were treated as one cohort per outcome and timepoint.

# Data items

We extracted study design, country, enrollment years, funding, sample size, follow-up, and loss to follow-up; age, sex, body mass index, smoking, operated levels, pathology (soft disc vs bony foraminal stenosis), and baseline alignment; technique details (plate or stand-alone construct, arthroplasty device, open vs tubular, uniportal vs biportal, facetectomy extent, outpatient status); arm pain, neck pain, Neck Disability Index, Odom or MacNab success, and minimal clinically important difference achievement at short-term (under 6 months), mid-term (6 to under 24 months), and long-term (24 months or more, and 60 months or more) timepoints; operative time, blood loss, length of stay, and return to work; complications; reoperations classified as index level, adjacent level, or contralateral; radiographic alignment, range of motion, and heterotopic ossification; and costs, perspective, currency and price year, QALYs, and incremental cost-effectiveness ratios.

# Study risk of bias assessment

Two reviewers independently assessed randomized trials with the Cochrane RoB 2 tool and non-randomized studies with ROBINS-I. For ROBINS-I, the pre-specified confounders were pathology type, disc height, sagittal alignment, axial neck pain, and central versus foraminal compression. Economic evaluations were appraised with the CHEERS 2022 checklist. Disagreements were resolved by consensus or by a third reviewer. Risk-of-bias plots were drawn with the robvis package in R.

# Effect measures

We used mean differences (standardized mean differences when scales differed) for continuous outcomes and risk ratios for dichotomous outcomes, with Peto odds ratios for events with an incidence under 1%. Visual analogue scales were converted to a 0 to 100 scale.

# Synthesis methods

Randomized and non-randomized studies were analyzed separately. For each direct comparison with at least two clinically similar studies, we pooled results with random-effects models (restricted maximum likelihood; [Hartung-Knapp adjustment]) in R ([version]; metafor [version]). Medians and interquartile ranges were converted to means and standard deviations using the methods of Wan et al. and Luo et al. unless data were severely skewed. Heterogeneity was summarized with I-squared, tau-squared, and 95% prediction intervals. Pre-specified subgroup analyses compared soft disc herniation with bony foraminal stenosis, posterior techniques (open, tubular, uniportal endoscopic, biportal endoscopic), and follow-up duration (under 2 years, 2 years or more, 5 years or more). Sensitivity analyses excluded mixed radiculopathy and myelopathy cohorts, studies at high or serious risk of bias, and administrative database studies. [If performed: A frequentist network meta-analysis was fitted with netmeta after transitivity was assessed by comparing the distribution of effect modifiers across comparisons; inconsistency was evaluated with node-splitting, and treatments were ranked by P-scores.] Costs were converted to 2026 US dollars using [exchange rates or purchasing power parities] and the US Consumer Price Index for medical care. Results that could not be pooled were summarized in structured tables.

# Reporting bias assessment

Funnel plots and Egger's test were used for outcomes with 10 or more studies.

# Certainty assessment

Two reviewers rated the certainty of evidence for arm pain, Neck Disability Index, index-level reoperation, adjacent-level reoperation, and overall complications with the GRADE approach, using GRADEpro.
