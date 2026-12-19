# Verification and platform status

Public beta review, 19 December 2026, Windows workspace. Test results below distinguish deterministic package behavior from agent responses. The official [OpenAI submission fields](https://developers.openai.com/plugins/deploy/submission) currently limit displayName and shortDescription to 30 characters, longDescription to 4,000, and each defaultPrompt to 128; the [package guide](https://developers.openai.com/plugins/build/plugins) places OpenAI metadata under `extensions.com.openai`. Our local validator checks those limits. OpenAI dashboard validation, policy review, approval, and public publication are separate steps and were **not** run.

## Local checks completed

- `python -m unittest discover -s tests -v`: record initialization, required evidence categories, incomplete and completed identity review, verified-only counts, correction invalidation, version 1 migration, job unknowns/staleness, private export, installer collision handling, metadata rejection, and generated ZIP contents.
- `python scripts/package.py`: local manifest, paths, icon, color, starter length, ten skill frontmatters and references. This is not a dashboard acceptance result.
- `python scripts/package.py --output ./dist/career-engine-beta.zip`: generated a release ZIP. The archive was opened and checked for root installer and packager scripts, tests, manifest, icon, all ten skill instructions and sibling references, checklist, record runtime, license and README. Generated private career data, `.test-work`, and caches were excluded.
- `python scripts/install_skills.py --target .test-work/live/.agents/skills`: staged ten skills in an isolated local directory. This proves file installation, not successful model activation.
- A fictional CLI smoke run initialized a private test record, recorded separate verified target-role and career-goal facts, reviewed `foundation.goals`, then passed `validate` and printed “Career foundation: 1 of 6 verified.”
- [First-run walkthroughs](first-run-example.md) and [behavioral cases](behavioral-cases.md) were reviewed against instructions using fictional blank, resume and JD inputs. They are manual checks, not model transcripts.

## Host activation results

| Host | Observed result | Status |
| --- | --- | --- |
| ChatGPT web | No eligible plugin draft or installed Try now card was available. | ZIP metadata checked locally only; upload, review, publication and first reply untested. |
| Codex CLI 0.179.0-alpha.5.1 | A read-only isolated run selected `get-started`, then could not read its file because the local app runtime provisioning service was unavailable. Its fallback reply explicitly said it had not inspected the workspace. | Discovery observed; activation and useful first reply **failed to verify**. No other skills were run live. |
| Claude Code | An earlier repository check with `claude plugin validate .` listed ten skills. The executable was unavailable in this review environment. | Prior structural validation only; live output untested. |
| Gemini CLI | Executable unavailable. | Directory layout and documented `/skills list` path only; live output untested. |

Job search, resume tailoring, LinkedIn/X writing, portfolio contribution claims, outreach and interview practice were reviewed in their `SKILL.md` instructions and fictional behavioral cases. They were not executed on a live host. The package does not claim those outputs were observed. Actual live job freshness, document rendering, accounts, external sending and application submission are outside this local beta check.

**Current verdict:** ready for local beta testing of the package and record engine. Public submission readiness remains unverified until an eligible OpenAI dashboard validates the ZIP and host activation cases pass. A public GitHub repository alone does not create a ChatGPT Try now card.
