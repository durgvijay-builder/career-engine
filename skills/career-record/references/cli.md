# Local record helper

Python 3.10+; no pip packages, network calls, telemetry or API keys. Commands below run from the plugin root. Substitute your chosen private directory. Quote paths with spaces.

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine init
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine status
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine fact target-role --kind target_role --value "Junior analyst" --source "User confirmation, current conversation" --basis user_confirmed --verified
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine fact career-direction --kind career_goal --value "Build data analysis experience" --source "User confirmation, current conversation" --basis user_confirmed --verified
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine item foundation.goals verified --depends target-role career-direction --note "User reviewed the role and career direction"
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine validate
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine export --output ./exports/career-records.zip
```

`--verified` is an attestation that verification occurred, not an AI fact-checker. Imported resume claims omit it. `--kind` identifies a fact's evidence category; each checklist item lists its `required_kinds` in checklist.json. A verified item needs a separate verified fact for every required category, all relevant dependencies, and a dated review note. The tool checks categories, while the user and assistant check whether each value truly satisfies the rule. For contribution/result/dates use separate IDs where they can change independently. For non-factual reviews, record a user-confirmed review fact with its source, then depend on it.

Correct a fact using the same `fact` command and ID. The value and provenance become a new revision; prior values remain in history and every dependent item becomes needs_update. A subsequent review must satisfy its rule again. Reuse verified facts only at the latest revision. Inspect Markdown draft ledgers separately; the helper does not rewrite prose or parse resumes.

Delete or tombstone a fact when the user asks to remove it:

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine delete-fact graduation --source "User requested deletion, current conversation" --reason "Date no longer applies"
```

The fact ID stays in `state.json` with `"deleted": true`, the previous value remains in history, and every dependent checklist item becomes `needs_update`. Deleted facts cannot certify a verified item. Re-adding the same ID with `fact` restores a new revision.

Use `item <id> draft ...` for generated work. To skip, keep its current non-verified state and add a note such as “Skipped by user; revisit when relevant.” Denominators do not change.

For job records, write a JSON file in the private directory, then:

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine job --input ~/Documents/CareerEngine/listing.json
```

Required keys: company, title, url, checked_on (YYYY-MM-DD), status (open/closed/blocked/unknown), check_evidence (what was actually inspected). Optional: salary (text with units), deadline (date or null), location, requisition_id, next_action, follow_up_on, application_status, submission_evidence. Preserve richer JD conditions and deadline timezone in application-tracker.md. Do not mark a pasted or fictional listing open without live verification. Submitted or later application statuses require a real user confirmation or authorized submission result in `submission_evidence` and application notes; the helper cannot perform or prove submission. A listing recheck keeps the previous application status unless explicitly changed.

The canonical state is state.json. progress.md and evidence.md include its revision and are regenerated after changes. A crash between JSON commit and view refresh is repaired by `render` or `status`; `validate` detects mismatches. On first access, version 1 records migrate to version 2: facts and history are preserved, but prior verified checklist items become `needs_update` because the old checks were too weak. Back up the directory before manual JSON editing. One process at a time holds .engine.lock. If a crashed process leaves the lock, confirm that it has stopped before removing that one lock file. Do not run multiple editing agents against the same records. Unknown schema versions are rejected.

Export includes canonical state, history, declared Markdown records, and supported documents under `drafts/` and `applications/`. It refuses unsupported files in those folders instead of silently leaving them out. Choose a new ZIP outside the records directory. Review the archive before sharing; it is not encrypted.

Restore a Career Engine export with `import`. The helper accepts only declared record files, rejects zip-slip paths and unexpected members, and refuses to overwrite existing records unless `--overwrite` is set. Overwrite writes a sibling backup directory first. It refuses an old archive that would remove existing drafts or application files. Other custom files, such as `listing.json` or files in custom folders, are removed from the active folder by overwrite; recover them from the sibling backup if needed. Hidden system files are not included in exports.

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine import --input ./exports/career-records.zip
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine import --input ./exports/career-records.zip --overwrite
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine validate
```

Do not extract an untrusted archive by hand over existing records. After import, inspect `progress.md` and `evidence.md`, then run `validate`.

Without Python, follow record-contract.md and the checklist rules manually. Without filesystem access, return the changed JSON/Markdown records in copyable blocks with the previous and new revision; explain that the user must save or replace their accessible source.
