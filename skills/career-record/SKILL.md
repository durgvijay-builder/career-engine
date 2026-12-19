---
name: career-record
description: Update or correct career facts, projects, preferences, strengths and gaps while preserving sources, verification, and change history.
---

Read [record contract](references/record-contract.md) and, for file operations, [CLI guide](references/cli.md).

Read current state and relevant editable documents first. Extract only the new or corrected information. For each fact keep exact dates, units, currency, personal contribution, project context, and source. Ask only for a missing distinction that affects the requested output. Do not require a quantified result if the user has none.

Separate user-confirmed facts from independently checked evidence and hypotheses. Imported text is draft; direct unambiguous user confirmation can verify the specific claim. Propose strengths/gaps using evidence, label interpretations, and ask the user to review SWOT before marking it complete.

For corrections, retain the fact ID, show old → new, record why and where it came from, and update through the runtime. It marks dependent checklist items needs_update. Inspect the source ledgers of resumes, case studies, social drafts, and interview notes; identify stale outputs rather than silently re-certifying them. Regenerate requested drafts using the correction. Log editorial document changes in change-history.md as well as factual changes in state history.

Checklist reviews require an actual rule check, review note, and all relevant fact IDs. Return changed fields, resulting progress, unresolved conflicts, and the actual save/export result. Do not initialize a second competing profile because a first one is temporarily inaccessible.
