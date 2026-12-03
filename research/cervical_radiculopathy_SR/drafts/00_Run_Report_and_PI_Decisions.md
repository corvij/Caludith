---
title: "Four-Arm Cervical Radiculopathy Systematic Review: Run Report and PI Decisions"
subtitle: "Protocol Steps 1, 3, 5 (pre-screen) and 6 (workbook) executed 2 to 3 December 2026"
---

# 1. Summary

The protocol was run as far as it can go without institutional database access, human screeners, and full-text PDFs.

- PubMed was searched with the protocol's string exactly as written. It returned 1,017 records.
- That string missed half of a 20-study test set of known relevant papers. The misses include the Ruetten 2008 RCT and most long-term FDA IDE arthroplasty reports, which the protocol itself lists as must-read studies. A revised string found all 20 and returned 2,737 records.
- After deduplication there were 2,740 unique records. Automated rules removed obvious exclusions (validated on a blind random sample). An AI pre-screen then read 958 abstracts against the Step 4 criteria.
- 340 records go forward to full-text review: 110 likely includes and 230 that need the full text to decide.
- The extraction workbook is built, with all six protocol tabs plus screening log, PRISMA counts, kappa, cohort-overlap tracker, RoB 2, ROBINS-I, CHEERS 2022, and GRADE sheets.
- Ten decisions need the PI before screening and extraction start. The most important one is whether to keep the FDA IDE arthroplasty trials, which enrolled mixed radiculopathy and myelopathy patients (Section 6, Decision 2).

# 2. What was run and what was not

| Protocol step | Status | Notes |
|---|---|---|
| Step 1 PICO(TS) | Used as written | Two wording problems found (Decisions 2 and 3) |
| Step 2 PROSPERO | Draft ready | Needs PI login to submit. See 01_PROSPERO_Registration_Draft |
| Step 3 Search | PubMed done | Embase, CENTRAL, and Web of Science need institutional access. Draft translations are in 03_Search_Strategy_Appendix_S1 for the librarian |
| Step 4 Eligibility | Applied at title/abstract | Criteria file: screening/SCREENING_CRITERIA.md |
| Step 5 Screening | AI pre-screen done | Human dual screening is still required. The AI result is a third opinion, not the decision of record |
| Step 6 Extraction | Workbook built | 340 candidates pre-loaded in Tab 1. No outcome data extracted yet (needs full texts) |
| Steps 7 and 8 | Sheets built | RoB 2, ROBINS-I, CHEERS 2022, GRADE templates ready |

# 3. Search results

| Search | Date (UTC) | Hits | Retrieved |
|---|---|---|---|
| Protocol string, verbatim | 2026-12-02 23:58 | 1,017 | 1,016 |
| Revised high-sensitivity string | 2026-12-03 00:00 | 2,737 | 2,736 |
| Union after deduplication | | | 2,740 |

One record in each search was a PubMed book-type entry that the export did not return.

## 3.1 Problems with the protocol string

1. **No "disk" spelling.** *Spine* and several US journals use "disk." The string only has "disc."
2. **No plural phrases.** "disc herniation"[tiab] does not match "disc herniations." This is why Ruetten 2008 was missed.
3. **The condition block requires a radiculopathy term.** Most FDA IDE arthroplasty reports describe "symptomatic cervical disc disease" and never use "radiculopathy" in the title or abstract. They drop out.
4. **Two phrases do nothing.** PubMed reported "tubular foraminotomy" and "FPECF" as not found in its phrase index.
5. **Acronym noise.** "PCF" also means posterior cervical fusion. The only 4 records found by the protocol string and not the revised string were all posterior fusion papers.

## 3.2 Seed-set test

Twenty known relevant papers were checked against both strings.

| Study | Protocol string | Revised string |
|---|---|---|
| FACET 1-yr, JAMA Neurol 2023 | Found | Found |
| FACET 2-yr, JBJS 2024 | Found | Found |
| FACET cost-effectiveness, Eur Spine J 2024 | Found | Found |
| Miller, Global Spine J 2026 (TriNetX) | Found | Found |
| Ruetten, Spine 2008 (endoscopic PCF vs ACDF RCT) | **Missed** | Found |
| Jayaram, Spine 2023 (PearlDiver 5-yr revisions) | **Missed** | Found |
| Nayak, Spine 2023 | Found | Found |
| Zhao, Eur Spine J 2026 | Found | Found |
| MacDowall, J Neurosurg Spine 2020 | Found | Found |
| Mobi-C IDE 7-yr, Radcliff 2017 | **Missed** | Found |
| Bryan IDE 10-yr, Lavelle 2019 | **Missed** | Found |
| ProDisc-C IDE 7-yr, Janssen 2015 | **Missed** | Found |
| ProDisc-C 7-yr, Loumeau 2016 | **Missed** | Found |
| SECURE-C IDE 7-yr, Vaccaro 2018 | **Missed** | Found |
| SECURE-C IDE 2-yr, Vaccaro 2013 | **Missed** | Found |
| ProDisc-C 7-yr cost-effectiveness, Radcliff 2016 | **Missed** | Found |
| Kim 2018 Markov cost-effectiveness | **Missed** | Found |
| Prestige IDE 7-yr, Burkus 2014 | Found | Found |
| M6-C IDE, Phillips 2021 | Found | Found |
| Bryan 10-yr ASD, Ghobrial 2019 | Found | Found |
| **Recall** | **10 of 20** | **20 of 20** |

Caveat: the revised string was written after seeing these misses, so 20 of 20 overstates its true recall. A fair test uses an independent seed set, for example the included studies of 3 or 4 recent reviews on the Citation_Chasing sheet. The librarian should run that check before the final search.

# 4. Screening pipeline

| Stage | Records | Method |
|---|---|---|
| Unique records | 2,740 | PMID deduplication |
| Ineligible publication type removed | 43 | Letters, comments, errata, retractions, operative videos (PubMed publication type) |
| Reviews and meta-analyses set aside | 408 | Not primary evidence. 131 relevant ones listed for citation chasing |
| Excluded by automated rules | 1,331 | Title rules (myelopathy-only, OPLL, trauma, tumor, multilevel/hybrid, lumbar-only, cadaveric, revision) and single-arm rule (abstract mentions only ACDF or only CDA) |
| Validation of automated rules | 150 random | Re-screened blind, mixed in with other records. 149 of 150 confirmed exclude. The one disagreement was a Dynamic Cervical Implant vs ACDF study, which is not one of the four arms. Estimated miss rate 0.7%, 95% CI 0.02% to 3.7% |
| AI title/abstract pre-screen | 958 | Single pass against Step 4 criteria. When unsure, forward |
| AI exclude | 619 | One PRISMA reason each |
| **Forwarded to full text** | **340** | 110 likely include, 230 unsure |

The 1,331 rule-excluded titles are listed in the Screening_Log. A one-hour title-only pass by a student would close the gap left by the sampling estimate.

![Interim PRISMA 2020 flow diagram](Figure1_PRISMA_interim.png){width=6.3in}

## 4.1 Evidence map of the 340 forwarded records

| Comparison | Likely include | Unsure | Total |
|---|---|---|---|
| ACDF vs CDA | 45 | 163 | 208 |
| ACDF vs PCF (open/tubular) | 33 | 11 | 44 |
| ACDF vs Endoscopic PCF | 12 | 4 | 16 |
| PCF (open/tubular) vs Endoscopic PCF | 8 | 4 | 12 |
| ACDF vs CDA vs PCF (three-arm) | 9 | 2 | 11 |
| CDA vs PCF | 2 | 1 | 3 |
| CDA vs Endoscopic PCF | 1 | 0 | 1 |
| Within posterior arm (open vs tubular; uniportal vs UBE) | 0 | 11 | 11 |
| Single-arm endoscopic (secondary tier candidates) | 0 | 28 | 28 |
| Other / unclear | 0 | 6 | 6 |

Designs: 108 RCT reports (many are repeat follow-ups of the same IDE trials; Bryan IDE alone has 15), 115 retrospective cohorts, 47 database or registry studies, 27 prospective cohorts, 17 economic evaluations, 24 single-arm series.

Most common flags on forwarded records: mixed radiculopathy and myelopathy (158), mixed single and multilevel (50), single-arm endoscopic secondary tier (28), within-arm posterior comparison (16), perioperative or 30-day outcomes only (15).

# 5. Fact check of the protocol's anchor studies

| Protocol statement | What the source says | Action |
|---|---|---|
| FACET RCT, JAMA Neurol 2023; JBJS 2024; Eur Spine J 2024 | All three exist. Broekema AEH, JAMA Neurol 2023;80:40-48 (PMID 36409485). Simoes de Souza NF, JBJS Am 2024;106:1653-1663 (PMID 39047120). Broekema AEH, Eur Spine J 2024;33:3087-3098 (PMID 38847818) | None |
| "Demonstrated 1-yr and 2-yr clinical noninferiority" | At 1 year, Odom success (0.88 vs 0.76) and arm pain met noninferiority, but the third primary outcome, decrease in arm pain, crossed the margin by 1.8 points. At 2 years all three primary outcomes met noninferiority | Say "noninferior at 2 years on all primary outcomes" |
| "81% vs 74% Odom success at 2 yrs" | Correct, but these are model-predicted proportions from a mixed-effects model | Label them as predicted proportions |
| FACET "lower costs, similar QALYs" | Correct. Societal costs EUR 28,046 vs 30,086. Healthcare costs EUR 12,248 vs 16,055. QALYs 1.58 vs 1.56 | None |
| Propensity-matched 5-year cohort, Global Spine J 2026 | Miller M et al., PMID 42670602, TriNetX. 5-yr reoperation PCF 9.5% vs ACDF 4.4%; PCF 10.0% vs CDA 2.8%; CDA 3.2% vs ACDF 4.5%. Numbers match | The abstract reports more early ED visits and ICU admissions with ACDF than CDA. It does not mention dysphagia. Confirm dysphagia in the full text before citing it |
| PCF index reoperation "about 5 to 10% at 5 yrs" | Jayaram 2023 (PearlDiver, 31,953 patients) reports 5-yr cumulative revision 19.0% for PCF vs 14.8% for ACDF. Nayak 2023 (PearlDiver, 1 to 2 levels) found the highest 6-month revision rate after CDA (6.9%) | Database rates vary widely with definitions. Do not quote one database's rate as the rate |
| Ruetten et al., Spine 2008 | Exists, PMID 18427313. RCT, 175 patients, full-endoscopic PCF vs microsurgical ACDF, 2-yr follow-up | Missed by protocol search (Section 3) |
| Wu et al., Pain Physician 2019 | Exists, PMID 30700067, but it is a meta-analysis of full-endoscopic vs microendoscopic PCF, not vs ACDF | It is a review, so use it for citation chasing, not as an included study |
| Section 2 table figures (ASD about 2 to 3%/yr, dysphagia 2 to 15%, HO, cost ranges) | No citations given | Each needs a source before it goes into the manuscript |

# 6. Decisions needed from the PI

Each has a recommendation. These should be settled before PROSPERO submission, because several change the registered PICO.

**Decision 1. Search string.** Recommend adopting the revised string and having the librarian translate it for Embase, CENTRAL, and Web of Science and validate it against an independent seed set.

**Decision 2. Mixed radiculopathy and myelopathy cohorts (the FDA IDE trials).** The protocol excludes mixed cohorts that cannot be split, but also names the IDE trials as essential benchmarks. Most IDE trials enrolled "radiculopathy and/or myelopathy." Read strictly, the exclusion removes nearly all randomized CDA vs ACDF evidence (158 forwarded records carry this flag). Recommend: include trials where radiculopathy is the predominant indication (a pre-specified threshold such as 80% or more, or a reported radiculopathy subgroup). Record the percentage in Tab 1. Run a sensitivity analysis without them. Say this in PROSPERO.

**Decision 3. "Unilateral."** Anterior trials almost never report laterality. Recommend: require single-level radiculopathy. Record unilateral as a characteristic where reported rather than using it as an eligibility filter.

**Decision 4. Anterior discectomy without fusion arms.** Some trials (for example the NECK trial) have an ACD-alone arm. The FORVAD trial abstract says "ACD," so its anterior arm needs checking. Recommend: exclude ACD-alone arms and keep the other arms from the same trial.

**Decision 5. Comparisons within one posterior arm** (open vs tubular, uniportal vs UBE; 16 flagged). These are not "two of the four arms," but protocol subgroup 2 needs them. Recommend: include them for the posterior-technique subgroup only, not the four-arm pooled comparisons.

**Decision 6. Single-arm endoscopic secondary tier** (28 candidates). Recommend: defer. Comparative endoscopic records (29 total) may be enough. Revisit after full-text review if the endoscopic arm is thin.

**Decision 7. Mixed single and multilevel cohorts** (50 flagged). Recommend: include only when single-level data are reported separately, as the protocol says. Many database studies will fail this.

**Decision 8. Option A (pairwise) vs Option B (network meta-analysis).** The network is a star around ACDF. Direct CDA vs PCF and CDA vs endoscopic links are 3 records and 1 record. The CDA trials enrolled different patients (central and mixed pathology, some myelopathy) than the posterior studies (foraminal only), which strains transitivity, the core NMA assumption. Recommend: start with Option A. Decide on NMA after extraction, perhaps limited to reoperation outcomes, with the biostatistician.

**Decision 9. Database overlap.** Multiple PearlDiver, TriNetX, MarketScan, NSQIP, and Swespine papers cover overlapping years. Recommend: at most one study per database per outcome and timepoint in any pooled analysis, chosen by largest sample and longest follow-up. The Cohort_Overlap sheet is set up for this.

**Decision 10. Reporting AI assistance.** PRISMA 2020 item 8 asks authors to report automation tools used in selection. Recommend: report the automated rules and AI pre-screen as automation tools, with the validation result. Keep human dual screening as the decision of record and report kappa between the two human reviewers.

# 7. What still needs people or access

1. **Embase, Cochrane CENTRAL, Web of Science.** Institutional subscriptions. Draft syntax is ready for the librarian.
2. **Trial registries** (ClinicalTrials.gov, WHO ICTRP) for unpublished or ongoing trials. Recommended, not in the original protocol.
3. **Human dual screening** in Rayyan or Covidence. Import search/union_records.ris (all 2,740 records). Compare against the AI pre-screen columns afterward.
4. **Full-text PDFs** for the 340 forwarded records. Many are paywalled. The Screening_Log has DOIs and PubMed links.
5. **PROSPERO submission** from the PI's account.
6. **Citation chasing** of the 131 relevant prior reviews (Citation_Chasing sheet; assign 30 to 35 per student).

# 8. Suggested next two weeks

| When | Task | Owner |
|---|---|---|
| This week | Settle Decisions 1 to 10 | PI |
| This week | Librarian validates revised string; runs Embase, CENTRAL, WoS | Lead student + librarian |
| This week | Submit PROSPERO (after Decisions 2 to 5) | PI + lead student |
| Week 2 | Dual title/abstract screening in Rayyan/Covidence; pilot the first 50 together | Two students |
| Week 2 | Title-only pass of the 1,331 rule-excluded records | One student |
| Week 2 | Start full-text retrieval for the 110 likely includes | Lead student |

# 9. Files

All files are in research/cervical_radiculopathy_SR in the Caludith repository.

| File | Contents |
|---|---|
| extraction/Cervical_Radiculopathy_SR_Extraction_Workbook.xlsx | Screening log (2,740 records), PRISMA counts, kappa, cohort overlap, Tabs 1 to 6b, RoB 2, ROBINS-I, CHEERS 2022, GRADE, citation chasing |
| drafts/Figure1_PRISMA_interim.png | Interim PRISMA 2020 flow diagram, 300 DPI |
| drafts/01_PROSPERO_Registration_Draft.docx | Field-by-field PROSPERO text |
| drafts/02_Methods_Draft.docx | PRISMA-ordered Methods section with placeholders |
| drafts/03_Search_Strategy_Appendix_S1.docx | Both PubMed strings, dates, counts, seed test, draft Embase/CENTRAL/WoS syntax |
| search/union_records.ris | All 2,740 records for Rayyan, Covidence, EndNote, or Zotero import |
| search/*_log.json | Exact search date, query translation, hit count |
| screening/SCREENING_CRITERIA.md | Criteria used for the pre-screen |
| screening/ai_screening_decisions.json | Every AI decision with reason, arms, design, flags |
| scripts/ | Code to rerun the search, triage, workbook, and diagram |
