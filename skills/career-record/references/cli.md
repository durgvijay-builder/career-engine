# Local record helper

Python 3.10+; no pip packages, network calls, telemetry or API keys. Commands below run from the plugin root. Substitute your chosen private directory. Quote paths with spaces.

```sh
python skills/career-record/scripts/engine.py --data ./career-data init
python skills/career-record/scripts/engine.py --data ./career-data status
python skills/career-record/scripts/engine.py --data ./career-data fact target-role --value "Junior analyst" --source "User confirmation, current conversation" --basis user_confirmed --verified
python skills/career-record/scripts/engine.py --data ./career-data item foundation.goals verified --depends target-role --note "User reviewed and confirmed current target role and direction"
python skills/career-record/scripts/engine.py --data ./career-data validate
python skills/career-record/scripts/engine.py --data ./career-data export --output ./exports/career-records.zip
```

`--verified` is an attestation that verification occurred, not an AI fact-checker. Imported resume claims omit it. Record multiple independent claims as separate fact IDs. For contribution/result/dates use separate IDs where they can change independently. The item command must list ALL relevant dependencies. For non-factual reviews, record a user-confirmed review fact with its source, then depend on that as well as factual inputs.

Correct a fact using the same `fact` command and ID. The value and provenance become a new revision; prior values remain in history and every dependent item becomes needs_update. A subsequent review must satisfy its rule again. Reuse verified facts only at the latest revision. Inspect Markdown draft ledgers separately; the helper does not rewrite prose or parse resumes.

Use `item <id> draft ...` for generated work. To skip, keep its current non-verified state and add a note such as “Skipped by user; revisit when relevant.” Denominators do not change.

For job records, write a JSON file in the private directory, then:

```sh
python skills/career-record/scripts/engine.py --data ./career-data job --input ./career-data/listing.json
```

Required keys: company, title, url, checked_on (YYYY-MM-DD), status (open/closed/blocked/unknown), check_evidence (what was actually inspected). Optional: salary (text with units), deadline (date or null), location, requisition_id, next_action, follow_up_on, application_status, submission_evidence. Preserve richer JD conditions and deadline timezone in application-tracker.md. Do not mark a pasted or fictional listing open without live verification. Submitted or later application statuses require a real user confirmation or authorized submission result in `submission_evidence` and application notes; the helper cannot perform or prove submission. A listing recheck keeps the previous application status unless explicitly changed.

The canonical state is state.json. progress.md and evidence.md include its revision and are regenerated after changes. A crash between JSON commit and view refresh is repaired by `render` or `status`; `validate` detects mismatches. One process at a time holds .engine.lock. If a crashed process leaves the lock, confirm that it has stopped before removing that one lock file. Do not run multiple editing agents against the same records. Back up the directory before manual JSON editing. Unknown schema versions are rejected.

Export includes canonical state, history, declared Markdown records and supported documents under drafts/. It excludes miscellaneous hidden files. Choose a new ZIP outside the records directory. Review the archive before sharing; it is not encrypted. Restore by extracting into a new private directory, inspect contents, then run validate/render. Do not extract an untrusted archive over existing records.

Without Python, follow record-contract.md and the checklist rules manually. Without filesystem access, return the changed JSON/Markdown records in copyable blocks with the previous and new revision; explain that the user must save or replace their accessible source.
