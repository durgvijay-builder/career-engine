# Verification and platform status

Checked on 18 December 2026 in the workspace on Windows. This log distinguishes local mechanics from model behavior and live host activation.

## Implemented and locally tested

- Python standard-library record initialization, provenance, verified-only counts, correction history, dependency invalidation, generated-view consistency, job canonicalization, null salary/deadline, stale/blocked/closed states, private export and public ZIP allowlist: `python -m unittest discover -s tests -v`.
- Portable manifest field/path/icon/starter checks: `python scripts/package.py`. This is a local check against the current documented rules, not official OpenAI dashboard validation.
- Claude Code 2.1.347: an earlier `claude plugin validate .` recognized ten skills. This validates packaging and discovery inventory, not activation by a live model. The executable was no longer available at the final check, so this was not rerun.
- Skill staging to a temporary local directory and collision refusal: test suite. It does not change the user’s installed skills.
- Release ZIP `dist/career-engine-0.1.0-final.zip`: allowlisted public files only, no private record paths. Relative Markdown links checked with no broken targets. The [first-run example](first-run-example.md) was reviewed against onboarding instructions; it is not a live ChatGPT transcript.

## Documented, not live tested

- ChatGPT web plugin import, installation, and **Try now** first reply. No eligible plugin UI session was available for testing. The default prompt and onboarding skill are locally checked; actual first reply requires a ChatGPT test install.
- Codex full plugin installation/UI activation. Codex CLI 0.179.0-alpha.5.1 is present; skill copy staging was tested, not a live model session.
- Claude Code live `--plugin-dir .` conversation and skill routing. Validation passed but no live model response was generated.
- Gemini CLI activation: CLI unavailable locally. Directory staging was tested only.
- Manual chatbot fallback: reviewed as instructions; no other chatbot connected.
- Live job finding, PDF/DOCX rendering, website build/hosting, external sending/application: require the user’s real request, host tools and accounts. No live job or employer record was invented to test these.

The [behavioral scenarios](behavioral-cases.md) give the review matrix for first run, JD-first, corrections, applications, social writing and interview practice. A separate independent agent evaluation was attempted but the approval service returned a usage-limit rejection, so no independent model behavior pass was completed. No approval bypass was used.
