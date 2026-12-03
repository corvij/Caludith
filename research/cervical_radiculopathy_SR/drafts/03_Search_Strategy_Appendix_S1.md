---
title: "Supplementary Table S1. Search Strategies (Draft)"
subtitle: "PubMed strings run and logged. Embase, CENTRAL, and Web of Science versions are drafts for librarian validation."
---

# A. PubMed/MEDLINE, protocol string (as written in the protocol)

Searched 2026-12-02 23:58:12 UTC. Results: 1,017 (1,016 retrieved).

PubMed warning: these quoted phrases were not found in the PubMed phrase index and contributed nothing: "tubular foraminotomy"[tiab], "FPECF"[tiab].

```
("Cervical Vertebrae"[MeSH] OR "cervical"[tiab]) AND ("Radiculopathy"[MeSH] OR "radiculopathy"[tiab] OR "foraminal stenosis"[tiab] OR "soft disc"[tiab] OR "disc herniation"[tiab] OR "nerve root compression"[tiab]) AND (("anterior cervical discectomy and fusion"[tiab] OR "ACDF"[tiab]) OR ("total disc replacement"[MeSH] OR "cervical disc arthroplasty"[tiab] OR "artificial disc replacement"[tiab] OR "CDA"[tiab] OR "CDR"[tiab] OR "ADR"[tiab]) OR ("foraminotomy"[MeSH] OR "posterior cervical foraminotomy"[tiab] OR "PCF"[tiab] OR "keyhole foraminotomy"[tiab] OR "tubular foraminotomy"[tiab] OR "microendoscopic"[tiab]) OR ("endoscopic"[tiab] AND ("foraminotomy"[tiab] OR "posterior cervical decompression"[tiab] OR "PECD"[tiab] OR "FPECF"[tiab] OR "biportal"[tiab] OR "UBE"[tiab]))) AND ("comparative"[tiab] OR "randomized"[tiab] OR "cohort"[tiab] OR "propensity"[tiab] OR "cost-effectiveness"[tiab] OR "economic"[tiab] OR "QALY"[tiab] OR "outcome*"[tiab])
```

# B. PubMed/MEDLINE, revised high-sensitivity string (recommended)

Searched 2026-12-03 00:00:55 UTC. Results: 2,737 (2,736 retrieved). Contains 1,013 of the 1,017 protocol-string records; the other 4 were posterior cervical fusion papers retrieved through the "PCF" acronym.

Changes from the protocol string:

1. Adds "disk" spellings and plural forms (disc herniations, disk herniation, herniated disk).
2. Adds "disc disease," "disk disease," and "degenerative disc/disk," plus MeSH Intervertebral Disc Displacement, Intervertebral Disc Degeneration, and Spinal Stenosis, so that FDA IDE arthroplasty trials are retrieved.
3. Replaces acronyms that cause noise (CDA, CDR, ADR, PCF, UBE) with spelled-out terms and truncation (arthroplasty, replacement, prosthesis, foraminotom*, laminoforaminotom*, endoscop*, biportal).
4. Broadens the design block (compared, versus, vs, follow-up, investigational device, Randomized Controlled Trial publication type).
5. Removes animal-only records.

```
("Cervical Vertebrae"[MeSH] OR cervical[tiab]) AND ("Radiculopathy"[MeSH] OR "Intervertebral Disc Displacement"[MeSH] OR "Intervertebral Disc Degeneration"[MeSH] OR "Spinal Stenosis"[MeSH] OR radiculopath*[tiab] OR radicular[tiab] OR "foraminal stenosis"[tiab] OR "foraminal stenoses"[tiab] OR "disc herniation"[tiab] OR "disc herniations"[tiab] OR "disk herniation"[tiab] OR "disk herniations"[tiab] OR "herniated disc"[tiab] OR "herniated disk"[tiab] OR "soft disc"[tiab] OR "soft disk"[tiab] OR "nerve root compression"[tiab] OR "disc disease"[tiab] OR "disk disease"[tiab] OR "degenerative disc"[tiab] OR "degenerative disk"[tiab]) AND ("anterior cervical discectomy"[tiab] OR "anterior cervical diskectomy"[tiab] OR "anterior cervical decompression"[tiab] OR ACDF[tiab] OR "Total Disc Replacement"[MeSH] OR "disc arthroplasty"[tiab] OR "disk arthroplasty"[tiab] OR "disc replacement"[tiab] OR "disk replacement"[tiab] OR "artificial disc"[tiab] OR "artificial disk"[tiab] OR "disc prosthesis"[tiab] OR "disk prosthesis"[tiab] OR "cervical arthroplasty"[tiab] OR "Foraminotomy"[MeSH] OR foraminotom*[tiab] OR laminoforaminotom*[tiab] OR keyhole[tiab] OR tubular[tiab] OR "posterior cervical discectomy"[tiab] OR "posterior cervical diskectomy"[tiab] OR "posterior cervical decompression"[tiab] OR microendoscop*[tiab] OR endoscop*[tiab] OR biportal[tiab] OR "Endoscopy"[MeSH]) AND (comparative[tiab] OR compared[tiab] OR comparison[tiab] OR versus[tiab] OR vs[tiab] OR randomized[tiab] OR randomised[tiab] OR "Randomized Controlled Trial"[pt] OR cohort[tiab] OR propensity[tiab] OR "cost-effectiveness"[tiab] OR "cost effectiveness"[tiab] OR cost[tiab] OR costs[tiab] OR economic[tiab] OR QALY[tiab] OR outcome*[tiab] OR "follow-up"[tiab] OR "investigational device"[tiab]) NOT ("Animals"[MeSH] NOT "Humans"[MeSH])
```

# C. Sensitivity check against known studies

| Study | PMID | Protocol string | Revised string |
|---|---|---|---|
| FACET 1-yr, Broekema, JAMA Neurol 2023 | 36409485 | Found | Found |
| FACET 2-yr, Simoes de Souza, JBJS 2024 | 39047120 | Found | Found |
| FACET cost-effectiveness, Broekema, Eur Spine J 2024 | 38847818 | Found | Found |
| Miller, Global Spine J 2026 | 42670602 | Found | Found |
| Ruetten, Spine 2008 | 18427313 | Missed | Found |
| Jayaram, Spine 2023 | 37339256 | Missed | Found |
| Nayak, Spine 2023 | 36255369 | Found | Found |
| Zhao, Eur Spine J 2026 | 42467208 | Found | Found |
| MacDowall, J Neurosurg Spine 2020 | 31731263 | Found | Found |
| Radcliff, Int J Spine Surg 2017 (Mobi-C 7-yr) | 29372135 | Missed | Found |
| Lavelle, Spine 2019 (Bryan 10-yr) | 30325888 | Missed | Found |
| Janssen, JBJS 2015 (ProDisc-C 7-yr) | 26537161 | Missed | Found |
| Loumeau, Eur Spine J 2016 (ProDisc-C 7-yr) | 26869078 | Missed | Found |
| Vaccaro, Int J Spine Surg 2018 (SECURE-C 7-yr) | 30276095 | Missed | Found |
| Vaccaro, Spine 2013 (SECURE-C 2-yr) | 24335629 | Missed | Found |
| Radcliff, J Neurosurg Spine 2016 (ProDisc-C cost) | 26824587 | Missed | Found |
| Kim, Spine 2018 (Markov cost) | 29642136 | Missed | Found |
| Burkus, J Neurosurg Spine 2014 (Prestige 7-yr) | 25036218 | Found | Found |
| Phillips, Spine J 2021 (M6-C) | 33096243 | Found | Found |
| Ghobrial, Neurosurgery 2019 (Bryan 10-yr ASD) | 29635520 | Found | Found |
| **Recall** | | **10/20** | **20/20** |

The revised string was written after these misses were seen, so this is not an independent validation. Before the final search, test both strings against the included studies of 3 or 4 recent systematic reviews (see the Citation_Chasing sheet in the workbook).

# D. Embase (Embase.com syntax), DRAFT

Emtree terms marked (verify) must be checked in the Emtree browser.

```
#1  'cervical spine'/exp OR cervical:ti,ab,kw
#2  'radiculopathy'/exp OR 'intervertebral disk hernia'/exp OR 'intervertebral disk degeneration'/exp (verify)
    OR radiculopath*:ti,ab,kw OR radicular:ti,ab,kw OR (foraminal NEAR/2 stenos*):ti,ab,kw
    OR ((disc OR disk) NEAR/2 (herniat* OR prolaps* OR disease* OR degenerat*)):ti,ab,kw
    OR 'soft disc':ti,ab,kw OR 'soft disk':ti,ab,kw OR 'nerve root compression':ti,ab,kw
#3  'anterior cervical discectomy and fusion'/exp (verify) OR 'foraminotomy'/exp OR 'endoscopic surgery'/exp (verify)
    OR 'intervertebral disk prosthesis'/exp (verify)
    OR (anterior NEAR/3 (discectom* OR diskectom* OR decompression*)):ti,ab,kw OR acdf:ti,ab,kw
    OR ((disc OR disk) NEAR/2 (arthroplast* OR replacement* OR prosthes*)):ti,ab,kw
    OR 'artificial disc*':ti,ab,kw OR 'artificial disk*':ti,ab,kw OR 'cervical arthroplast*':ti,ab,kw
    OR foraminotom*:ti,ab,kw OR laminoforaminotom*:ti,ab,kw OR keyhole:ti,ab,kw OR tubular:ti,ab,kw
    OR microendoscop*:ti,ab,kw OR endoscop*:ti,ab,kw OR biportal:ti,ab,kw
#4  compar*:ti,ab,kw OR versus:ti,ab,kw OR vs:ti,ab,kw OR random*:ti,ab,kw OR cohort*:ti,ab,kw
    OR propensity:ti,ab,kw OR cost*:ti,ab,kw OR economic*:ti,ab,kw OR qaly*:ti,ab,kw
    OR outcome*:ti,ab,kw OR 'follow up':ti,ab,kw
#5  #1 AND #2 AND #3 AND #4
#6  #5 NOT ('animal'/exp NOT 'human'/exp)
#7  #6 NOT ('conference abstract'/it OR 'conference review'/it OR 'editorial'/it OR 'letter'/it OR 'note'/it)
```

# E. Cochrane CENTRAL (Cochrane Library advanced search), DRAFT

Restrict results to the Trials tab.

```
#1  MeSH descriptor: [Cervical Vertebrae] explode all trees
#2  cervical:ti,ab,kw
#3  #1 OR #2
#4  MeSH descriptor: [Radiculopathy] explode all trees
#5  MeSH descriptor: [Intervertebral Disc Displacement] explode all trees
#6  MeSH descriptor: [Intervertebral Disc Degeneration] explode all trees
#7  (radiculopath* OR radicular OR (foraminal NEAR/2 stenos*)
     OR ((disc OR disk) NEAR/2 (herniat* OR prolaps* OR disease* OR degenerat*))
     OR "nerve root compression"):ti,ab,kw
#8  #4 OR #5 OR #6 OR #7
#9  MeSH descriptor: [Total Disc Replacement] explode all trees
#10 MeSH descriptor: [Foraminotomy] explode all trees
#11 ((anterior NEAR/3 (discectom* OR diskectom* OR decompression)) OR ACDF
     OR ((disc OR disk) NEAR/2 (arthroplast* OR replacement* OR prosthes*))
     OR "artificial disc" OR "artificial disk" OR foraminotom* OR laminoforaminotom*
     OR keyhole OR tubular OR microendoscop* OR endoscop* OR biportal):ti,ab,kw
#12 #9 OR #10 OR #11
#13 #3 AND #8 AND #12
```

# F. Web of Science Core Collection, DRAFT

Document types: Article, Early Access.

```
TS=(cervical)
AND TS=(radiculopath* OR radicular OR (foraminal NEAR/2 stenos*)
        OR ((disc OR disk) NEAR/2 (herniat* OR prolaps* OR disease* OR degenerat*))
        OR "nerve root compression")
AND TS=("anterior cervical discectomy" OR "anterior cervical diskectomy" OR "anterior cervical decompression"
        OR ACDF OR ((disc OR disk) NEAR/2 (arthroplast* OR replacement* OR prosthes*))
        OR "artificial disc*" OR "artificial disk*" OR foraminotom* OR laminoforaminotom*
        OR keyhole OR tubular OR microendoscop* OR endoscop* OR biportal)
AND TS=(compar* OR versus OR random* OR cohort* OR propensity OR cost* OR economic*
        OR QALY* OR outcome* OR "follow-up")
```

# G. Trial registries (recommended addition)

ClinicalTrials.gov and WHO ICTRP: condition "cervical radiculopathy" with each intervention term (discectomy, fusion, arthroplasty, disc replacement, foraminotomy, endoscopic). Record trials that are completed without results or ongoing.
