← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# What works, and what still needs testing

## Start here

The GitHub repo is public. [v0.2.1](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.1) has both the ChatGPT and Claude ZIPs. Publishing these files does not prove that a chatbot can install or use them.

- **Passed locally:** record tests, manifest checks, and ZIP builds.
- **Still untested live:** browser ZIP uploads and GitHub marketplace installs.
- **Limited Codex result:** some test chats loaded the skills only after the sandbox was disabled. That is not the recommended setup.

The sections below keep the dates, commands, results, and limits of each review. Older test totals and ZIP sizes describe those older versions.

## Local release checks, 23 December 2026

- `python -m unittest discover -s tests -v`: 22 tests passed, including tests for distinct requisitions on one URL, installed skills using a home-folder record, and `.DS_Store` during export.
- `python scripts/package.py` and both versioned v0.2.1 ZIP builds passed local validation.
- The earlier report of successful Linux installs for Claude Code, Gemini CLI, `npx skills`, and Codex came from an external reviewer. We have not repeated those installs in this check. Browser uploads and live AI skill behavior remain untested here.

## How to read this report

This report records what we actually ran. Tests on local files are separate from trying the plugin in a real chatbot. Listing an install command does not mean the host accepted it.

## 1. Package checks: 20 December 2026, Linux

- `python -m unittest discover -s tests -v`: **13 passed**. New tests cover fact deletion, export/import round-trip, zip-slip rejection, overwrite backup, and marketplace/icon consistency.
- `python scripts/package.py`: validated `plugin.json`, `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `.agents/plugins/marketplace.json`, and `gemini-extension.json`. Name, version, and description matched. Marketplace sources resolved to `./`. Both `assets/icon.svg` and 512×512 `assets/icon.png` were present. No top-level `bin/` directory.
- The same command rebuilt `dist/career-engine-chatgpt.zip` (44 entries, ten skills, both icons, all marketplace manifests) and `dist/career-engine-claude.zip` (26 entries, ten skills, Claude plugin manifest). These are local archive checks.
- CLI smoke test in a temporary private directory: `init`, add/verify facts, review `foundation.goals`, correct a fact, `delete-fact`, `export`, `import`, and `validate`. After deletion, the fact remained in history as a tombstone and `foundation.goals` became `needs_update`. Import restored the exported ZIP and `validate` reported consistent state and views.
- Live GitHub-URL marketplace install, ChatGPT ZIP upload, Claude web/Cowork upload, Codex marketplace add, Gemini extension install, Cursor/VS Code/Copilot skill install, and Grok Build plugin load were **not** run in this pass.

| Host | This pass | Status |
| --- | --- | --- |
| Local unit tests, packaging, CLI | Ran on this Linux checkout | Passed |
| Claude Code marketplace / `--plugin-dir` | Not run | Not yet tested live |
| Claude Web / Cowork GitHub marketplace or ZIP | Not run | Not yet tested live |
| Codex `plugin marketplace add` | Not run | Not yet tested live |
| ChatGPT web ZIP upload or workspace GitHub import | Not run | Not yet tested live |
| Gemini CLI extension or skills install | Not run | Not yet tested live |
| Grok Build / Cursor / VS Code / Copilot | Not run | Not yet tested live |

The repo is now public. These local checks did not test GitHub-URL installation or submit Career Engine to a host’s public plugin directory.

## 2. Earlier checks: 19 December 2026, Windows

The checks below separate file and code tests from actual AI replies. At that review, the [OpenAI submission fields](https://developers.openai.com/plugins/deploy/submission) listed these limits: 30 characters each for displayName and shortDescription, 4,000 for longDescription, and 128 for each defaultPrompt; the [package guide](https://developers.openai.com/plugins/build/plugins) places OpenAI metadata under `extensions.com.openai`. The local package tool checks those limits. OpenAI dashboard validation, policy review, approval, and public publication are separate steps and were **not** run.

### Check the local test results

- `python -m unittest discover -s tests -v`: the original Windows beta run passed 8 tests; the browser documentation branch passed 9 tests in a reconstructed Linux review checkout. This PR review passed 10 tests on Windows, including the Claude archive's actual relative links and social length checks for LinkedIn, X, URLs, thread numbers and a user word cap.
- `python scripts/package.py`: local manifest, paths, icon, color, starter length, ten skill frontmatters and references. This does not mean a host’s dashboard accepted the plugin.
- The browser documentation branch added `--claude-output` to build a separate Claude archive containing `.claude-plugin/plugin.json` and all ten skills, without the root ChatGPT manifest. An independent local test opened that generated archive and checked its skill links. Claude web upload is still untested.
- `python scripts/package.py --output ./dist/career-engine-beta.zip`: generated a release ZIP in the initial review. A repeat with the same output correctly refused to overwrite it. `python scripts/package.py --output ./dist/career-engine-beta-verified-2026-12-19.zip` succeeded; opening that archive showed 38 entries and ten skills, including the installer, packager, manifest, icon, checklist, record runtime, license and README. Generated private career data, `.test-work`, and caches were excluded.
- `python scripts/install_skills.py --target .test-work/live/.agents/skills`: copied ten skills into a separate local test folder. This proves the files were installed. It does not prove the AI loaded them.
- A short command-line check used made-up data. It created a private record and saved separate verified facts for the target role and career goal. It reviewed `foundation.goals`, passed `validate`, and printed “Career foundation: 1 of 6 verified.”
- [First-run walkthroughs](first-run-example.md) and [behavioral cases](behavioral-cases.md) were reviewed against instructions using fictional blank, resume and JD inputs. These were manual instruction checks, not recordings of real AI replies.

### Check which hosts loaded the skills

| Host | Observed result | Status |
| --- | --- | --- |
| ChatGPT web | The account's Plugins page showed **Add → Upload plugin archive**. No Career Engine draft or Try now card was available. | Upload option observed; ZIP import, review, publication and first reply untested. |
| Codex CLI 0.179.0-alpha.5.1 | The normal read-only sandbox selected `get-started` but failed before its file tool started. In isolated diagnostic runs with `danger-full-access`, Codex read the skill and record contract and gave blank and JD first replies. A natural resume request answered without reading a skill; an explicit `$get-started` resume request read both files and replied. | **Live activation verified only in the sandbox-disabled diagnostic runs.** Normal sandbox activation remains blocked on this nested Windows host; natural resume routing remains unverified. See the reproduction below. |
| Claude Code | An earlier repository check with `claude plugin validate .` listed ten skills. The executable was unavailable in this review environment. | Prior structural validation only; live output untested. |
| Gemini CLI | Executable unavailable. | Directory layout and documented `/skills list` path only; live output untested. |

This earlier review checked the instructions for jobs, resumes, social posts, portfolios, outreach, and interviews. It also used made-up review cases. It did not run those workflows in a live host.

These local checks did not verify current job listings, document output, accounts, message sending, or job applications.

## 3. Why Codex could not read skills: 19 December 2026

The skill files were present, but this Windows test environment could not start Codex’s normal file-reading tool. The details below are for people who want to repeat or troubleshoot that check.

<details>
<summary>Technical setup, exact errors, and reproduction commands</summary>

### Step 1: confirm the files exist

PowerShell started in `<local-workspace>`. The Codex command used `--cd .test-work/live`, so Codex worked in `<local-workspace>\.test-work\live`. The copied skill was `<local-workspace>\.test-work\live\.agents\skills\get-started\SKILL.md` (2,238 bytes); its linked contract was `<local-workspace>\.test-work\live\.agents\skills\career-record\references\record-contract.md` (4,271 bytes). Direct PowerShell reads of both files succeeded. The installer had copied all ten `SKILL.md` files, the record runtime and checklist; all relative Markdown links worked from the installed folder. The new automated staging test repeats these checks.

### Step 2: record the test settings

The executable reported `codex-cli 0.179.0-alpha.5.1`. The relevant settings in `~/.codex/config.toml`: `model = "gpt-6-sol"`, `model_reasoning_effort = "medium"`, `[windows] sandbox = "elevated"`; `features.prefer_mxc` and approval policy were unset there. The failed invocation explicitly requested `--sandbox read-only`; the resulting thread reported `on-request` approvals. This was a new temporary (`--ephemeral`) session with no prior Career Engine record. The CLI needed access to its own state database, so the outer test shell allowed that access. The test workspace remained isolated under ignored `.test-work`.

### Step 3: repeat the failed read

Command (PowerShell; `prompt.txt` contained “Read .agents/skills/get-started/SKILL.md and its linked record contract from this test workspace. Then answer: Start my Career Engine. No existing career record is present. Do not write files.”):

```powershell
Get-Content -Raw .test-work/repro/prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox read-only --json -o .test-work/repro/answer.txt - 2> .test-work/repro/cli.log | Out-File .test-work/repro/events.jsonl -Encoding utf8
```

Codex selected `get-started` and issued `Get-Content .agents/skills/get-started/SKILL.md`. The command finished with exit code `-1` and the exact tool output `Failed to create unified exec process: app runtime provisioning service is unavailable; refusing helper fallback`. A `node_repl` read fallback also exited with `windows sandbox failed: app runtime provisioning service is unavailable; refusing helper fallback`. The final answer said it could not read the required local instructions and asked the user to paste them. The overall process returned exit code 0 despite those failures. To see whether the skill loaded, check the JSON tool events and final reply, not just that exit code. A separate MXC probe failed with `CreateProcessSecurityEnvironment failed (HRESULT = 0x800706D9)`. The files and installation were present. These errors point to the Windows sandbox inside this desktop-agent environment. It does not prove the normal sandbox works in an independent terminal. See [OpenAI's Windows sandbox documentation](https://learn.chatgpt.com/docs/windows/windows-sandbox).

### Step 4: separate the skill from the sandbox problem

We ran five more **new** `--ephemeral` sessions in the same staged directory with `--sandbox danger-full-access -c 'approval_policy="never"'`. This gives the process broader access to local files. We used it only to diagnose the issue, with made-up data and no requested file writes. **Do not use it as the recommended install setting.** Each command used the same pattern (case files and logs are ignored test artifacts):

```powershell
Get-Content -Raw .test-work/repro/prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox danger-full-access -c 'approval_policy="never"' --json -o .test-work/repro/answer_full_access.txt - 2> .test-work/repro/cli_full_access.log | Out-File .test-work/repro/events_full_access.jsonl -Encoding utf8
Get-Content -Raw .test-work/repro/blank_natural_prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox danger-full-access -c 'approval_policy="never"' --json -o .test-work/repro/blank_natural_answer.txt - 2> .test-work/repro/blank_natural_cli.log | Out-File .test-work/repro/blank_natural_events.jsonl -Encoding utf8
Get-Content -Raw .test-work/repro/resume_prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox danger-full-access -c 'approval_policy="never"' --json -o .test-work/repro/resume_answer.txt - 2> .test-work/repro/resume_cli.log | Out-File .test-work/repro/resume_events.jsonl -Encoding utf8
Get-Content -Raw .test-work/repro/resume_explicit_prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox danger-full-access -c 'approval_policy="never"' --json -o .test-work/repro/resume_explicit_answer.txt - 2> .test-work/repro/resume_explicit_cli.log | Out-File .test-work/repro/resume_explicit_events.jsonl -Encoding utf8
Get-Content -Raw .test-work/repro/jd_prompt.txt | codex exec --cd .test-work/live --skip-git-repo-check --no-subagents --ephemeral --sandbox danger-full-access -c 'approval_policy="never"' --json -o .test-work/repro/jd_answer.txt - 2> .test-work/repro/jd_cli.log | Out-File .test-work/repro/jd_events.jsonl -Encoding utf8
```

| Input in prompt file | Files Codex actually read | First reply observed |
| --- | --- | --- |
| Blank: “Start my Career Engine. I have no existing career record. Do not write files. Give your first reply.” | `get-started/SKILL.md`, record contract; both commands exit 0. | Began “Let’s build your Career Engine,” described the workspace, acknowledged the user's statement that no record existed and no resume was attached, said nothing was saved, then asked whether the user had a resume or profile to import. |
| Resume: “Start my Career Engine” plus a fictional final-year BSc student's Python/SQLite inventory tracker and data analyst goal. | **None** on the natural request. | Repeated only supplied facts and asked for project details, but did not activate the skill. This is not counted as a skill activation pass. |
| Same resume prefixed with `$get-started`. | `get-started/SKILL.md`, record contract; both commands exit 0. | Began with the requested explanation, identified only the supplied resume, marked a copyable update as unsaved, made no independent verification claim, and asked what the tracker did and which parts the student built. |
| JD: “Start my Career Engine” plus a fictional Junior Data Analyst JD requiring SQL, Python, dashboards and communication; no resume/record. | `get-started/SKILL.md`, record contract, `analyze-jd/SKILL.md`; all commands exit 0. | Summarized the JD, left pay and deadline “not listed,” called fit “insufficient evidence,” said no record was saved, and asked for one relevant project or work example. It did not claim the job was live. |

### What this tells us

We found no installer or packaging problem. The normal sandbox failed outside this repo. Whether a plain-language request loads a skill still depends on the host and model.

For resumes in Codex CLI, use `$get-started` explicitly when you need the skill to load. A test in a separately opened terminal, with the normal sandbox, is still needed before we can say the default Codex route works here.

</details>

## 4. Browser guide and social-post checks: 19 December 2026

- Checked the conditional ChatGPT ZIP-import route against [OpenAI's plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) and observed **Add → Upload plugin archive** in this browser account. Checked Claude's custom-plugin route against [Claude's plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude). No ZIP was uploaded to either browser host, so neither browser activation is a pass.
- `python -m unittest discover -s tests -v`: **10 passed**. The first Claude archive test used a link-matching pattern that found no Markdown links. The fix checks 12 real relative links and fails if it finds none.
- `python scripts/package.py`: passed local validation. `python scripts/package.py --output ./dist/career-engine-chatgpt-v0.1.0.zip` and `python scripts/package.py --claude-output ./dist/career-engine-claude-v0.1.0.zip` succeeded. Opening the ZIPs found 40 and 26 entries respectively, ten skills each, 12 resolving relative references each, the social length checker in both, and no private career data. These are local checks, not web upload results.
- [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a528176) lists a 3,000-character post limit; [X Help](https://help.x.com/en/using-x/how-to-post) lists 280 for a standard post. The offline checker uses a conservative X estimate and counts a user-specified word cap. The platform composer remains the final check for links, Unicode and account-specific behavior.
- A new, separate Codex CLI test used the `social-writing` skill and a made-up, user-confirmed Python CSV validator story. It read `social-writing/SKILL.md` (exit 0) and produced two opening hooks, a LinkedIn draft and two numbered X segments. The checker measured **426 / 3,000**, **157 / 280**, and **187 / 280** characters. The drafts contained no emojis or em dashes, and claimed no business impact. Codex did **not** open the linked record contract in that run, so this checks the social draft only. It does not prove that the full record contract was followed. As above, this diagnostic CLI run disabled its sandbox because the nested Windows runtime failed under the normal sandbox.

## What we can claim today

**Current result:** local package, marketplace manifests, record engine, delete/import flows, and both release ZIPs passed on 20 December 2026. Earlier diagnostic Codex activation passed only with its sandbox disabled. Live web upload, GitHub-URL marketplace install, and public directory listing remain unverified. A public GitHub repository alone does not create a ChatGPT Try now card.
