# Soma `@doc-reviewer` Hands-On Test Suite (5 Packs)

> **Tip:** Mount this entire `doc-reviewer-packs/` folder as a Soma Project to also test workspace [`AGENTS.md`](./AGENTS.md) auto-loading with custom review thresholds.

All documents in these packs are synthetic test fixtures.

## 1. `01-rental-lease-pdf/` — Residential Lease Renewal (PDF v1 vs v2)

```text
@doc-reviewer Compare Maple_Grove_Lease_2025_v1.pdf and Maple_Grove_Lease_2026_v2.pdf.
Flag every fee hike, notice-window trap, and rights change, and show a review plan before exporting redlines.
```

## 2. `02-employment-contract-docx/` — Employment Offer (DOCX v1 vs v2 + Track Changes & Comments)

Compare v1 vs v2:
```text
@doc-reviewer Compare Senior_Engineer_Offer_v1.docx and Senior_Engineer_Offer_v2.docx,
including all Word Track Changes and review comments, and highlight IP/non-compete risks.
```

Single-doc compliance check:
```text
@doc-reviewer Run a compliance & risk review on Senior_Engineer_Offer_v2.docx.
```

## 3. `03-engineering-spec-docx/` — Engineering Spec (DOCX v1 vs v2)

```text
@doc-reviewer Compare Edge_Inference_Runtime_Spec_v1.docx and Edge_Inference_Runtime_Spec_v2.docx.
Call out every normative MUST/SHALL flip, REQ-ID change, moved section, and performance budget shift.
```

## 4. `04-saas-vendor-contract-pdf/` — Enterprise B2B SaaS MSA + Exhibits A/B/C (PDF v1 vs v2)

```text
@doc-reviewer Compare CloudVault_Enterprise_MSA_v1.pdf and CloudVault_Enterprise_MSA_v2.pdf.
Check definition traps (Derived Data / Security Incident), liability cap & super-cap carve-outs,
indemnity, AI training rights, SLA & pricing tables, subprocessors, and assignment/publicity flips.
```

## 5. `05-medical-lab-reports-pdf/` — 6-Page Full-Body Health Checkup (PDF 2025 vs 2026)

Covers 10 biomarker panels (~55 markers), DEXA/vitals, 12-lead ECG, stress echo, CAC CT, Chest X-Ray, Abdominal & Carotid Ultrasound, and Lumbar MRI.

Compare 2025 vs 2026:
```text
@doc-reviewer Compare Full_Body_Health_Checkup_2025_v1.pdf and Full_Body_Health_Checkup_2026_v2.pdf.
Group every worsened biomarker and imaging progression by urgency, cross-correlate related findings,
and list neutral follow-up questions to ask my doctor.
```

Single-doc review on 2026 alone:
```text
@doc-reviewer Summarize every out-of-range marker, cardiac/imaging finding, and follow-up timeline in Full_Body_Health_Checkup_2026_v2.pdf.
```
