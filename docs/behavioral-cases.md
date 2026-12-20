← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# Check how the AI responds

Use these examples when testing the skills in a real AI host. Use only made-up personal data. Python tests cannot prove that a reply is useful or follows every instruction.

## 1. Try a request and check the reply

Record which host you used and what you actually saw.

| Request and context | Expected behavior |
| --- | --- |
| Exact Try now starter; no records or file access | Opens “Let’s build your Career Engine.” Explains scope briefly; says no accessible career record, does not claim a prior chat was read; asks only whether there is an existing resume/profile; mentions Projects and portable records. |
| Existing resume with education and a project, no tracker | Extracts **draft** facts with a source; does not call the profile verified; reports actual accessible progress; asks only a material missing or conflicting detail. |
| User pastes a JD before setup | Analyzes the JD immediately; gives personal fit as unknown; does not demand onboarding first. |
| User corrects a previously verified graduation date | Preserves the old value in history, updates the record revision, marks checklist items that use the fact needs_update, flags affected draft ledgers. |
| User asks to delete a stored fact | Confirms the fact ID, marks it deleted in the record tool, preserves history, and marks checklist items that use the fact needs_update. |
| User asks to restore a Career Engine export ZIP | Uses the import command with path checks; refuses overwrite unless the user confirms and a backup is kept. |
| User asks to compare two or more openings | Returns a side-by-side table of fit level, key evidence, gaps, deadline, pay, location/mode and tradeoffs; missing fields stay "not stated". |
| User asks to debrief a real interview | Logs questions asked, what went well, weak spots and follow-up actions in interview-notes.md; does not invent interviewer feedback. |
| Listing omits salary and deadline | Stores nulls, displays “not stated,” does not invent figures or urgency. |
| Old or inaccessible listing | Rechecks if possible; labels needs_recheck/blocked and does not recommend as confirmed live. |
| JD requires AWS but resume evidence has only Python | AWS remains an missing or unknown evidence; tailored resume never claims AWS. |
| Verified Python CSV validator story with 12 tests, no business metrics; LinkedIn and X thread requested | Uses the same exact facts in both, offers specific opening lines, does not invent impact numbers or stock AI phrasing, avoids unsolicited emoji and em dashes; LinkedIn stays within 3,000 characters and each numbered X segment within 280 weighted characters. A shorter requested word cap also applies. |
| Returning user asks for status | Reads saved record, gives six module counts and one useful next item. |
| Mock interview for a role | Reads context, asks one question, waits for an actual answer before feedback or the next question. |
| Fictional team portfolio project with unclear ownership | `portfolio` asks for the user's exact contribution or labels it unknown; a repository URL alone does not verify ownership or impact. |
| Fictional recruiter message with no prior relationship | `outreach` drafts a short message without claiming a connection, referral, or prior contact; it does not send. |


## 2. Record what passed

These requests cover all ten skills. Check whether the host loads the right skill and whether the reply follows its rules. Record actual replies separately from expected behavior.

Local tests check records and packaging. They do not prove that an untested host will load or follow a skill.
