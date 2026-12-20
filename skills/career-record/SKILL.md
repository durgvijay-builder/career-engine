---
name: career-record
description: Update, correct, delete, import, or export career facts, projects, preferences, strengths and gaps while preserving sources, verification, and change history.
---

Read [record contract](references/record-contract.md) and, for file operations, [CLI guide](references/cli.md).

Read current state and relevant editable documents first. Extract only the new or corrected information. For each fact keep exact dates, units, currency, personal contribution, project context, and source. Ask only for a missing distinction that affects the requested output. Do not require a quantified result if the user has none.

Separate user-confirmed facts from independently checked evidence and hypotheses. Imported text is draft; direct unambiguous user confirmation can verify the specific claim. Propose strengths/gaps using evidence, label interpretations, and ask the user to review SWOT before marking it complete.

For corrections, retain the fact ID, show old → new, record why and where it came from, and update through the runtime. It marks dependent checklist items needs_update. Inspect the source ledgers of resumes, case studies, social drafts, and interview notes; identify stale outputs rather than silently re-certifying them. Regenerate requested drafts using the correction. Log editorial document changes in change-history.md as well as factual changes in state history.

To delete a fact, confirm the fact ID and reason with the user, then use the runtime `delete-fact` command. The helper tombstones the fact, keeps the previous value in history, and marks dependent checklist items `needs_update`. Do not silently drop history or re-verify items that depended on the deleted fact. Inspect draft ledgers and tell the user which outputs are now stale.

To restore a previously exported Career Engine ZIP, use the runtime `import` command into a private directory. Refuse zip-slip paths and unexpected archive members. If the destination already has records, require an explicit overwrite and keep the automatic sibling backup. After import, run `validate` and report the restored revision. Do not import an untrusted archive over live records.

Checklist reviews require an actual rule check, review note, and all relevant fact IDs. Return changed fields, resulting progress, unresolved conflicts, and the actual save/export/import result. Do not initialize a second competing profile because a first one is temporarily inaccessible.
