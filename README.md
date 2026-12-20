# Career Engine

Career Engine is a free, open-source AI plugin that keeps a verified career profile and uses it for job search, applications, portfolio stories, LinkedIn and X writing, outreach, and interview practice. It is a portable bundle of ten agent skills. You can start from a resume, a job description, one project, or a blank page. There is no Day 1–15 sequence and no required module order.

Progress is artifact-based: each module reports **X of Y verified**. Imported claims stay drafts until you confirm them. Confirmed facts, sourced facts, inferences, and generated drafts stay separate. A generated answer cannot verify itself.

**Install from a GitHub URL only after this repository is public.** Until then, use a release ZIP, a local checkout, or the starter prompt in [the browser guide](docs/use-in-browser.md).

## Install

| Host | Copy-paste steps |
| --- | --- |
| **Claude Code** | `/plugin marketplace add durgvijay-builder/career-engine` then install `career-engine@career-engine`. From a shell: `claude plugin marketplace add durgvijay-builder/career-engine` then `claude plugin install career-engine@career-engine`. |
| **Claude Web / Cowork** | Add a marketplace with `https://github.com/durgvijay-builder/career-engine`, then install Career Engine. Or upload the Claude release ZIP from [Releases](https://github.com/durgvijay-builder/career-engine/releases). |
| **Codex** | `codex plugin marketplace add durgvijay-builder/career-engine`, then install `career-engine` from that marketplace. |
| **ChatGPT Web** | Upload the ChatGPT release ZIP where your account allows plugin archives. Workspace admins can import the GitHub marketplace from Admin → Plugins. If upload is unavailable, paste the starter prompt in [docs/use-in-browser.md](docs/use-in-browser.md). |
| **Grok Build / Cursor / VS Code / GitHub Copilot** | Load this repository as an Agent Plugin, or run `npx skills add durgvijay-builder/career-engine`. |
| **Gemini CLI** | `gemini extensions install https://github.com/durgvijay-builder/career-engine`. You can also run `gemini skills install https://github.com/durgvijay-builder/career-engine`. |
| **Any other chatbot** | Paste the portable starter prompt and keep Markdown records as described in [docs/use-in-browser.md](docs/use-in-browser.md). |

GitHub-URL installation needs a public repository and a host that can read it. ZIP import, marketplace install, and a pasted starter prompt are different routes. The GitHub **Code → Download ZIP** source archive is not a substitute for the ChatGPT or Claude release ZIPs. Career Engine is not listed in the public ChatGPT or Claude plugin directories yet. Live web upload and activation status is recorded in [docs/verification.md](docs/verification.md).

After install, say: **Start my Career Engine.**

## Five-minute first run

1. Install Career Engine with the row that matches your host.
2. Start a new chat and say `Start my Career Engine.` If a resume request does not load the skill, invoke `get-started` explicitly.
3. Choose a private records folder outside this repository, for example `~/Documents/CareerEngine`. If the host can run Python 3.10+:

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine init
```

4. Share a resume, one project, or a target role. Confirm only the facts you want stored. Imported resume lines stay drafts until you confirm them.
5. Ask `What is verified, and what should I do next?` You should see counts such as `Career foundation: 0 of 6 verified` until reviewed items meet their checklist rules.

If the chat cannot write files, ask for a copyable Markdown update, save it privately, and paste the latest version into the next chat.

## What you can ask

| You want to… | Ask… | Skill |
| --- | --- | --- |
| Begin or import a resume | “Start my Career Engine. Here is my resume.” | `get-started` |
| Add or correct a fact | “Add my project” or “Correct my graduation date.” | `career-record` |
| Delete a fact | “Delete the outdated internship fact and keep the history.” | `career-record` |
| Export or import records | “Export my Career Engine records” or “Import this Career Engine ZIP.” | `career-record` |
| See progress | “What is verified, and what should I do next?” | `career-status` |
| Look for opportunities | “Find current backend internships in Pune and show checked links.” | `jobs` |
| Compare openings | “Compare these two roles side by side.” | `jobs` |
| Understand a role | “Analyze this job description against my evidence.” | `analyze-jd` |
| Prepare an application | “Tailor my resume to this JD without inventing results.” | `build-application` |
| Present a project | “Write a portfolio case study showing my exact contribution.” | `portfolio` |
| Write posts and hooks | “Draft a LinkedIn post and a short X thread about this project, with two opening hooks.” | `social-writing` |
| Contact someone | “Draft a short recruiter message for this opening.” | `outreach` |
| Practice | “Run a mock interview, one question at a time.” | `interview-prep` |
| Debrief a real interview | “Debrief today’s interview: questions asked, what went well, weak spots, and follow-ups.” | `interview-prep` |

These are examples, not a required order. Jobs need live browsing to verify current openings. Website builds, DOCX/PDF export, sending, and publishing depend on the host's tools and a separate request from you.

Social drafts use a specific opening hook and your real voice where available. LinkedIn posts target the 3,000-character cap; each standard X post or thread segment targets 280 weighted characters, including numbering and links. The [social-writing skill](skills/social-writing/SKILL.md) includes an offline checker. Decorative emojis and em dashes appear only when you explicitly request them.

## How progress works

The local record helper stores facts, sources, correction history, job checks, and checklist progress in a **private folder you choose**. Only reviewed items with the required evidence count toward progress, such as `Career foundation: 3 of 6 verified`. The six modules are career foundation, jobs, resume and applications, portfolio and presence, outreach, and interviews. Skip is a note, not completion. Read the [record contract](skills/career-record/references/record-contract.md) and [checklist](skills/career-record/references/checklist.json) for the precise rules.

`state.json` is the authoritative record. `progress.md` and `evidence.md` are generated views. Longer drafts stay editable as Markdown.

## Private records, updates, export, and import

Never place a private resume or career records in this public repository. Choose a folder outside the checkout. The ignored `./career-data` folder is available for local testing.

```sh
python skills/career-record/scripts/engine.py --data ./career-data init
python skills/career-record/scripts/engine.py --data ./career-data fact target-role --kind target_role --value "Junior analyst" --source "User confirmation" --basis user_confirmed --verified
python skills/career-record/scripts/engine.py --data ./career-data delete-fact target-role --source "User requested deletion" --reason "Role changed"
python skills/career-record/scripts/engine.py --data ./career-data status
python skills/career-record/scripts/engine.py --data ./career-data export --output ./exports/career-records.zip
python skills/career-record/scripts/engine.py --data ./career-data import --input ./exports/career-records.zip
python skills/career-record/scripts/engine.py --data ./career-data validate
```

Correct a fact with the same `fact` ID. Delete tombstones the fact, keeps history, and marks dependent checklist items `needs_update`. Import restores a Career Engine ZIP after path checks. If the destination already has records, pass `--overwrite`; the helper writes a sibling backup first. Exports include private history and are **not encrypted**. Inspect an archive before sharing it. See the [CLI guide](skills/career-record/references/cli.md).

A browser chat may have no filesystem access. In that case, keep copyable Markdown records and provide the latest version in a future chat. A ChatGPT or Claude Project can keep related context together; it is not automatic synchronization between products.

## Uninstall

- **Claude Code:** `/plugin uninstall career-engine@career-engine`, then `/plugin marketplace remove career-engine` if you no longer need the marketplace.
- **Claude Web / Cowork:** Customize → Plugins, disable or remove Career Engine, and remove the marketplace if you added it.
- **Codex:** `codex plugin marketplace remove career-engine` after uninstalling the plugin from the marketplace list.
- **Gemini CLI:** `gemini extensions uninstall career-engine`.
- **Copied skills:** delete the Career Engine skill folders from the host skills directory you installed into, such as `.agents/skills/` or `.gemini/skills/`.
- **Private records:** uninstalling the plugin does not delete `~/Documents/CareerEngine` or another folder you chose. Remove that folder yourself if you want the records gone.

## Platform compatibility

| Host | Install route | Live status |
| --- | --- | --- |
| Claude Code | Marketplace add, or `claude --plugin-dir .` from a checkout | Structural validation only in earlier reviews; live routing not yet tested in this pass. |
| Claude Web / Cowork | GitHub marketplace URL or Claude ZIP upload | Not yet tested live. |
| Codex | `codex plugin marketplace add` or local skill copy | Earlier diagnostic CLI runs are recorded in [verification](docs/verification.md). Marketplace add from GitHub is not yet tested live. |
| ChatGPT Web | ZIP upload where enabled, workspace GitHub import, or starter prompt | Upload menu previously observed; ZIP import and Try now not yet tested. |
| Grok Build / Cursor / VS Code / Copilot | Agent Plugin load or `npx skills add` | Not yet tested live. |
| Gemini CLI | Extension or skills install from the GitHub URL | File layout only; live activation not yet tested. |
| Other chatbots | Starter prompt + Markdown records | Manual preview only. |

Details, dates, and limitations are in [docs/verification.md](docs/verification.md) and [docs/use-in-browser.md](docs/use-in-browser.md).

## Local coding-agent setup

Clone this repository into a trusted folder. Python 3.10+ is required for the optional installer and record helper; the skills themselves are Markdown. The ChatGPT release ZIP contains the local installer. The smaller Claude web ZIP is for upload and does not contain those scripts.

```sh
python scripts/install_skills.py --target ./.agents/skills
```

The installer copies all ten skills and refuses to overwrite existing ones. For Claude Code from a checkout: `claude --plugin-dir .`.

## For maintainers

```sh
python -m unittest discover -s tests -v
python scripts/package.py
```

`python scripts/package.py` validates every marketplace and plugin manifest, then rebuilds `dist/career-engine-chatgpt.zip` and `dist/career-engine-claude.zip`. You can also pass `--output` and `--claude-output`. These are **local packaging checks**, not proof that a web service accepts the upload.

## Accuracy and privacy

Career Engine must distinguish confirmed facts, sourced facts, inferences, and drafts. It must not invent qualifications, project ownership, metrics, pay, deadlines, or job links. A pasted JD is useful for analysis but does not prove the vacancy is still open. The local record helper has no network or telemetry; a chatbot and its connected services have their own privacy policies. The plugin does not automatically sync across products, apply to jobs, send messages, or publish content.

Original work is under the [MIT License](LICENSE). Workshop prompts and third-party skills are not bundled; see [third-party notes](THIRD_PARTY.md).
