---
name: jobs
description: Find and track live job opportunities using target roles and practical constraints, with source checks and honest browsing fallbacks.
---

Read [record contract](../career-record/references/record-contract.md). Reuse target roles, location, start date, work mode, eligibility, pay preferences and search effort. Ask only for a blocking unknown.

Use available live browsing, preferably employer career pages and relevant local portals. Search with non-identifying criteria. Open each candidate listing; record exact URL, company, title, location, remote policy, eligibility, posted date if stated, checked date, salary/currency/period if stated, deadline/timezone if stated, and open/closed/blocked/unknown status. Missing salary or deadline is null / “not stated,” never zero or a guess. A search snippet or successful HTTP response alone does not prove an opening is open.

Deduplicate by employer requisition ID when supplied, otherwise canonical URL (remove only known tracking parameters, retain job-identifying query parameters). Keep separate requisitions separate. Re-check stored openings and preserve previous checks in history. Flag closed deadlines and inaccessible/stale listings; do not include them as verified-live recommendations. Surface fees or suspicious identity mismatches without declaring legitimacy from appearance alone.

Return a sourced shortlist, practical tradeoffs, date checked, unknowns, and next actions. Do not pad to a requested count with unverified openings. For blocked browsing, explicitly state the limitation and produce ready-to-use searches such as `site:company.example/careers "<target role>" "<location>"`; use actual known company domains only or omit the domain constraint. A pasted JD can be analyzed but is not verified live.

Write jobs through the runtime job command and application events in application-tracker.md. Drafting does not change application status to submitted. For fit assessment use analyze-jd; for full deliverables use build-application. No automated applications.
