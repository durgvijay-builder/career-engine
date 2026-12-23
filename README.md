<div align="center">

<img src="assets/banner.png" width="1280" alt="Career Engine: your free AI career coach for resumes, internships, LinkedIn and X posts, and mock interviews, without making things up." />

[![License: MIT](https://img.shields.io/badge/License-MIT-175C51)](LICENSE)
[![Latest release: v0.2.1](https://img.shields.io/badge/Latest_release-v0.2.1-F59E0B)](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.1)
![Skills: 10 portable skills](https://img.shields.io/badge/Skills-10_portable_skills-0F766E)
![Works with ChatGPT, Claude, Codex, Gemini, Cursor](https://img.shields.io/badge/Works_with-ChatGPT_·_Claude_·_Codex_·_Gemini_·_Cursor-334155)

[Quick Start](#quick-start) · [How It Works](#how-it-works) · [What You Can Ask](#what-you-can-ask) · [Install](#install) · [Docs Map](#docs-map) · [Privacy & Trust](#privacy--trust)

</div>

## Why Career Engine?

- Stop re-pasting your resume into every new chat. Keep a reusable career record and share it when your chat needs it.
- Start anywhere: a resume, a job description, a project, or a blank page. No forced “Day 1 to Day 15” checklist.
- Designed not to invent achievements. Drafts stay drafts until you verify them.

Career Engine is free and open source. Its ten portable skills help your AI use your real background for jobs, applications, writing, and interviews. Available tools and install options vary by host; see the [compatibility notes](#install).

## How It Works

![Four steps: connect to your AI, share your background once, ask for help, and track verified progress.](assets/workflow.png)

Share what you have, confirm the facts, and ask for the help you need today. Keep your latest record in a private folder or Project and provide it when you change chats or tools; there is no automatic sync between products.

<a id="quick-start"></a>

## Quick Start (Choose Your Path)

### Path A — Browser users: no coding needed

1. Open the [v0.2.1 release](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.1). Download `career-engine-chatgpt-v0.2.1.zip` for ChatGPT or `career-engine-claude-v0.2.1.zip` for Claude.
2. Follow the [browser guide](docs/use-in-browser.md) to upload the ZIP if your account supports it. No upload option? Use the guide’s [copy-paste starter](docs/use-in-browser.md#try-it-in-any-chat) in any chatbot. This is a manual preview, not a full plugin install.
3. Start a chat. Share a resume, one project, or a target role, and confirm only the facts you want saved. If the chat cannot save files, ask for a Markdown update, save it privately, and bring it to your next chat.

Browser uploads and marketplace activation have **not yet been tested live**. A public GitHub release does not mean Career Engine is listed in a chatbot’s plugin directory.

### Path B — Coding agents and terminals

Choose the command for your tool. These are documented install routes; check the [tested / not-yet-tested table](#install) below.

**Claude Code**

```sh
claude plugin marketplace add durgvijay-builder/career-engine && claude plugin install career-engine@career-engine
```

In Windows PowerShell 5.1, run the two commands separately; `&&` needs PowerShell 7 or a compatible shell.

**Codex** — add the marketplace, then choose `career-engine` from its plugin list.

```sh
codex plugin marketplace add durgvijay-builder/career-engine
```

**Cursor and other supported coding agents** — choose your host when prompted.

```sh
npx skills add durgvijay-builder/career-engine
```

**Gemini CLI**

```sh
gemini extensions install https://github.com/durgvijay-builder/career-engine
```

If a resume request does not load the skill, invoke `get-started` explicitly (`$get-started` in Codex). If your host can run Python 3.10+, you can create private records from a local checkout:

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine init
```

> **First message to send:** `Start my Career Engine.`

## What You Can Ask

| Your goal | Copy a prompt | Skills used |
| --- | --- | --- |
| Getting started | “Start my Career Engine. Here is my resume.” / “What is verified, and what should I do next?” | `get-started`, `career-status` |
| Keeping your profile up to date | “Add my project.” / “Correct my graduation date.” / “Delete the outdated internship fact and keep the history.” / “Export my records.” / “Import this Career Engine ZIP.” | `career-record` |
| Jobs & comparisons | “Find current backend internships in Pune and show checked links.” / “Compare these two roles side by side.” | `jobs` |
| Resumes & applications | “Analyze this job description against my evidence.” / “Tailor my resume to this JD without inventing results.” | `analyze-jd`, `build-application` |
| Portfolio | “Write a portfolio case study showing my exact contribution.” | `portfolio` |
| LinkedIn/X posts & hooks | “Draft a LinkedIn post and a short X thread about this project, with two opening hooks.” | `social-writing` |
| Outreach | “Draft a short recruiter message for this opening.” | `outreach` |
| Mock interviews & debriefs | “Run a mock interview, one question at a time.” / “Debrief today’s interview: questions asked, what went well, weak spots, and follow-ups.” | `interview-prep` |

Use these in any order. Live job checks need browsing. Building a website, exporting DOCX/PDF files, sending messages, or publishing needs the right host tools and a separate request from you.

Social drafts use a specific opening hook and your voice where available. LinkedIn drafts target 3,000 characters. Each standard X post or numbered thread segment targets 280 weighted characters, including links. The [social-writing skill](skills/social-writing/SKILL.md) has an offline checker. Check the platform composer before posting. Decorative emojis and em dashes appear only if you request them.

## How Progress Works

![Fictional progress preview: career foundation 4 of 6 verified, jobs 2 of 4 verified, and resume and applications 3 of 4 verified. Drafts stay drafts until you confirm.](assets/progress-preview.png)

**X of Y verified** means X checklist items have been reviewed and have the required evidence. Imported claims start as drafts. Generated answers cannot verify themselves. A new record may show `Career foundation: 0 of 6 verified`; the image above is an example, not your progress.

The six areas are career foundation, jobs, resume and applications, portfolio and presence, outreach, and interviews. Skipping an item adds a note; it does not mark it complete. See the [record contract](skills/career-record/references/record-contract.md) and [checklist](skills/career-record/references/checklist.json) for the full rules.

Keep private career data **outside this public repo**. The local helper saves facts, sources, correction history, job checks, and progress in a folder you choose. `state.json` is the main record; `progress.md` and `evidence.md` are generated views. Longer drafts stay editable as Markdown. Without file access, ask for a copyable update and save it yourself. Projects can hold related context, but do not sync your data between products.

## Docs Map

| Guide | Read this if… |
| --- | --- |
| [Browser guide](docs/use-in-browser.md) | You want to start in ChatGPT, Claude, or another chatbot without a terminal. |
| [Fictional example](examples/fictional-start.md) | You want to see how a student’s project becomes a truthful career story. |
| [First-run walkthroughs](docs/first-run-example.md) | You want to know what should happen with a blank start, resume, or job description. |
| [CLI guide](skills/career-record/references/cli.md) | You want commands to save, correct, delete, export, or import records. |
| [Record contract](skills/career-record/references/record-contract.md) | You need the exact rules for facts, evidence, and updates. |
| [Progress checklist](skills/career-record/references/checklist.json) | You want to see what evidence each progress item needs. |
| [Verification report](docs/verification.md) | You want to know what passed and what has not been tested live. |
| [Behavior review cases](docs/behavioral-cases.md) | You want examples to check how an AI should respond. |
| [How the project is built](docs/implementation-map.md) | You want a quick tour of the files and tools. |
| [Sources and research](docs/sources.md) | You want the source links and review history. |
| [Contributing](CONTRIBUTING.md) | You want to improve the project or report a problem. |
| [Third-party notes](THIRD_PARTY.md) | You want to understand what was researched and what is bundled. |
| [MIT License](LICENSE) | You want the terms for using, changing, or sharing the project. |

<a id="install"></a>

<details>
<summary>Full Platform Install &amp; Compatibility Table</summary>

| Host | Copy-paste steps |
| --- | --- |
| **Claude Code** | `/plugin marketplace add durgvijay-builder/career-engine` then install `career-engine@career-engine`. From a shell: `claude plugin marketplace add durgvijay-builder/career-engine` then `claude plugin install career-engine@career-engine`. |
| **Claude Web / Cowork** | Add a marketplace with `https://github.com/durgvijay-builder/career-engine`, then install Career Engine. Or upload the Claude release ZIP from [Releases](https://github.com/durgvijay-builder/career-engine/releases). |
| **Codex** | `codex plugin marketplace add durgvijay-builder/career-engine`, then install `career-engine` from that marketplace. |
| **ChatGPT Web** | Upload the ChatGPT release ZIP where your account allows plugin archives. Workspace admins can import the GitHub marketplace from Admin → Plugins. If upload is unavailable, paste the starter prompt in [docs/use-in-browser.md](docs/use-in-browser.md). |
| **Grok Build / Cursor / VS Code / GitHub Copilot** | Load this repository as an Agent Plugin, or run `npx skills add durgvijay-builder/career-engine`. |
| **Gemini CLI** | `gemini extensions install https://github.com/durgvijay-builder/career-engine`. You can also run `gemini skills install https://github.com/durgvijay-builder/career-engine`. |
| **Any other chatbot** | Paste the portable starter prompt and keep Markdown records as described in [docs/use-in-browser.md](docs/use-in-browser.md). |

This repository is public. GitHub-URL installation still needs a host that supports it. ZIP import, marketplace install, and a pasted starter prompt are different routes. The GitHub **Code → Download ZIP** source archive is not a substitute for the ChatGPT or Claude release ZIPs. Career Engine is not listed in the public ChatGPT or Claude plugin directories yet. Live web upload and activation status is recorded in [docs/verification.md](docs/verification.md).


### What has been tested?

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

### Local coding-agent setup

Clone this repository into a trusted folder. Python 3.10+ is required for the optional installer and record helper; the skills themselves are Markdown. The ChatGPT release ZIP contains the local installer. The smaller Claude web ZIP is for upload and does not contain those scripts.

```sh
python scripts/install_skills.py --target ./.agents/skills
```

The installer copies all ten skills and refuses to overwrite existing ones. For Claude Code from a checkout: `claude --plugin-dir .`.

</details>

<details>
<summary>Optional Python CLI Commands (Init, Update, Delete, Export, Import)</summary>

Never place a private resume or career records in this public repository. Choose a folder outside the checkout. The helper expands `~` to your home folder, including on Windows. It rejects data folders inside the repository.

```sh
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine init
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine fact target-role --kind target_role --value "Junior analyst" --source "User confirmation" --basis user_confirmed --verified
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine delete-fact target-role --source "User requested deletion" --reason "Role changed"
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine status
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine export --output ./exports/career-records.zip
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine import --input ./exports/career-records.zip
python skills/career-record/scripts/engine.py --data ~/Documents/CareerEngine validate
```

Correct a fact with the same `fact` ID. Delete tombstones the fact, keeps history, and marks dependent checklist items `needs_update`. Import restores a Career Engine ZIP after path checks. If the destination already has records, pass `--overwrite`; the helper writes a sibling backup first. Exports include private history and are **not encrypted**. Inspect an archive before sharing it. See the [CLI guide](skills/career-record/references/cli.md).

A browser chat may have no filesystem access. In that case, keep copyable Markdown records and provide the latest version in a future chat. A ChatGPT or Claude Project can keep related context together; it is not automatic synchronization between products.

</details>

<details>
<summary>Uninstall Instructions</summary>

- **Claude Code:** `/plugin uninstall career-engine@career-engine`, then `/plugin marketplace remove career-engine` if you no longer need the marketplace.
- **Claude Web / Cowork:** Customize → Plugins, disable or remove Career Engine, and remove the marketplace if you added it.
- **Codex:** `codex plugin marketplace remove career-engine` after uninstalling the plugin from the marketplace list.
- **Gemini CLI:** `gemini extensions uninstall career-engine`.
- **Copied skills:** delete the Career Engine skill folders from the host skills directory you installed into, such as `.agents/skills/` or `.gemini/skills/`.
- **Private records:** uninstalling the plugin does not delete `~/Documents/CareerEngine` or another folder you chose. Remove that folder yourself if you want the records gone.

</details>

<details>
<summary>For Maintainers (Tests &amp; Building Release ZIPs)</summary>

```sh
python -m unittest discover -s tests -v
python scripts/package.py
```

`python scripts/package.py` validates every marketplace and plugin manifest, then rebuilds `dist/career-engine-chatgpt.zip` and `dist/career-engine-claude.zip`. You can also pass `--output` and `--claude-output`. These are **local packaging checks**, not proof that a web service accepts the upload.

</details>

<a id="privacy--trust"></a>

## Privacy, Honesty & License

Career Engine must distinguish confirmed facts, sourced facts, inferences, and drafts. It must not invent qualifications, project ownership, metrics, pay, deadlines, or job links. A pasted JD is useful for analysis but does not prove the vacancy is still open. The local record helper has no network or telemetry; a chatbot and its connected services have their own privacy policies. The plugin does not automatically sync across products, apply to jobs, send messages, or publish content.

Original work is under the [MIT License](LICENSE). Workshop prompts and third-party skills are not bundled; see [third-party notes](THIRD_PARTY.md).
