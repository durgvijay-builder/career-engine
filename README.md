# Career Engine

Career Engine helps you turn your real experience into a reusable career profile, then use it for job searches, applications, portfolio stories, professional posts, outreach, and interviews. It is a free, open-source collection of ten agent skills. You can begin with a resume, a job description, one project, or a blank page. There is no Day 1–15 sequence.

**Status:** public beta source and downloadable ZIPs are available in [GitHub Releases](https://github.com/durgvijay-builder/career-engine/releases). Career Engine is not yet listed in the public ChatGPT or Claude plugin directories. Installing a plugin from a ZIP and trying the workflow in an ordinary browser chat are different routes.

## Start in a browser

**Want to try it now, without a terminal?** Open [the browser guide](docs/use-in-browser.md), copy its starter message into ChatGPT or Claude, and add your resume or a JD if you have one. This is a manual preview; it does not install the ten skills or save a portable record automatically.

**Have an installation ZIP?**

| Browser | How to start | Current status |
| --- | --- | --- |
| ChatGPT web | Download the **ChatGPT plugin ZIP** from [Releases](https://github.com/durgvijay-builder/career-engine/releases). When your account allows it, use **Plugins → Add → Upload plugin archive** (or **Add ZIP file**), then select Career Engine and say “Start my Career Engine.” A public **Try now** card requires separate review, approval, and publication. | The upload menu was visible in a browser account; ZIP import and Try now have not been tested. |
| Claude web | Download the **Claude plugin ZIP** from [Releases](https://github.com/durgvijay-builder/career-engine/releases). Open **Customize → Plugins → Add → Upload plugin**, then check for Career Engine skills in chat using `/` or **+**. Say “Start my Career Engine.” | Claude web upload has not been tested. |

The ChatGPT and Claude ZIPs have different manifests. The GitHub **Code → Download ZIP** source archive is not an install-ready substitute. The [browser guide](docs/use-in-browser.md) has the full steps, official help links, and an option for accounts without plugin upload. If you use a private ChatGPT or Claude Project, keep your related chats and selected career files there. Project memory and access vary by product and settings; the assistant should tell you what it actually read.

## What can I ask it to do?

| You want to… | Ask… | Skill |
| --- | --- | --- |
| Begin or import a resume | “Start my Career Engine. Here is my resume.” | `get-started` |
| Fix or add a career fact | “Add my project” or “Correct my graduation date.” | `career-record` |
| See progress | “What is verified, and what should I do next?” | `career-status` |
| Look for opportunities | “Find current backend internships in Pune and show checked links.” | `jobs` |
| Understand a role | “Analyze this job description against my evidence.” | `analyze-jd` |
| Prepare an application | “Tailor my resume to this JD without inventing results.” | `build-application` |
| Present a project | “Write a portfolio case study showing my exact contribution.” | `portfolio` |
| Write posts | “Draft a LinkedIn post and a short X thread about this project.” | `social-writing` |
| Contact someone | “Draft a short recruiter message for this opening.” | `outreach` |
| Practice | “Run a mock interview, one question at a time.” | `interview-prep` |

These are examples, not a required order. Jobs need live browsing to verify current openings. A website build, DOCX/PDF export, sending, and publishing depend on the host's tools and a separate request from you.

Social drafts use a specific opening hook and the user's real voice where available. LinkedIn posts target its 3,000-character cap; each standard X post or thread segment targets 280 weighted characters, including numbering and links. The [social-writing skill](skills/social-writing/SKILL.md) and its offline checker cover length and optional user word caps. Decorative emojis and em dashes appear only when the user explicitly requests them. Check the final text in the platform composer before posting.

## How does it remember my career?

The local record helper stores facts, sources, correction history, job checks, and checklist progress in a **private folder you choose**. Only reviewed items with the required evidence count toward progress, such as “Career foundation: 3 of 6 verified.” Imported resume claims start as drafts; a generated answer cannot verify itself. The six modules are career foundation, jobs, resume and applications, portfolio and presence, outreach, and interviews. Read the [record contract](skills/career-record/references/record-contract.md) and [checklist](skills/career-record/references/checklist.json) for the precise rules.

A browser chat may have no access to local files or reliable file saving. In that case, ask for a **copyable Markdown update**, save it privately, and provide the latest version in a future chat or another chatbot. A ChatGPT or Claude Project can help keep related context together, but it is not automatic synchronization between products. Never place your private resume or career records in this public repository.

## Use from a local coding agent

Clone this repository into a trusted folder. The ChatGPT release ZIP also contains the local installer; the smaller Claude web ZIP is for upload and does not contain those scripts. Run commands from the source checkout or extracted ChatGPT ZIP. Python 3.10+ is required for the optional installer and record helper; the skills themselves are Markdown.

| Host | Local setup | What was tested |
| --- | --- | --- |
| Codex | `python scripts/install_skills.py --target ./.agents/skills`; reopen the workspace and ask “Start my Career Engine.” If a resume request does not load the skill, invoke `$get-started` explicitly. | Isolated first replies worked in sandbox-disabled diagnostic runs. Normal sandbox activation on the nested Windows test host remains blocked by a Codex runtime error. |
| Claude Code | Start in this folder with `claude --plugin-dir .`, then ask “Start my Career Engine.” | The Claude adapter passed structural validation; live model routing was not tested in this beta pass. |
| Gemini CLI | `python scripts/install_skills.py --target ./.gemini/skills`; open Gemini CLI here, check `/skills list`, then ask “Start my Career Engine.” | File staging passed; live Gemini activation was not tested. |

The installer copies all ten skills to the target you choose and refuses to overwrite existing ones. [Verification details](docs/verification.md) record the exact checks and limitations.

## Private records and exports

Choose a private folder outside the public checkout, such as `~/Documents/CareerEngine`. The ignored `./career-data` folder is also available for local testing. In filesystem mode, `state.json` is the authoritative record; `progress.md` and `evidence.md` are generated views. Longer drafts stay editable as Markdown.

```sh
python skills/career-record/scripts/engine.py --data ./career-data init
python skills/career-record/scripts/engine.py --data ./career-data status
python skills/career-record/scripts/engine.py --data ./career-data export --output ./exports/career-records.zip
```

The export includes private history and is **not encrypted**. Inspect it before sharing it with a chatbot or another person. See the [CLI guide](skills/career-record/references/cli.md) for adding facts and reviewing checklist items.

## For maintainers

Build separate archives from the source checkout:

```sh
python -m unittest discover -s tests -v
python scripts/package.py
python scripts/package.py --output ./dist/career-engine-chatgpt.zip
python scripts/package.py --claude-output ./dist/career-engine-claude.zip
```

The ChatGPT archive uses the root `plugin.json`; the Claude archive contains `.claude-plugin/plugin.json` and the ten complete skills. These are **local packaging checks**, not proof that either web service accepts the upload. The downloadable beta archives are for users whose accounts support import; browser upload and live skill routing still need testing. ChatGPT public directory submission also depends on publisher eligibility, dashboard checks, review, approval, and publication. See [verification status](docs/verification.md), [implementation map](docs/implementation-map.md), and [contributing guide](CONTRIBUTING.md).

## Accuracy and privacy

Career Engine must distinguish confirmed facts, sourced facts, inferences, and drafts. It must not invent qualifications, project ownership, metrics, pay, deadlines, or job links. A pasted JD is useful for analysis but does not prove the vacancy is still open. The local record helper has no network or telemetry; a chatbot and its connected services have their own privacy policies. The plugin does not automatically sync across products, apply to jobs, send messages, or publish content.

Original work is under [MIT](LICENSE). Workshop prompts and third-party skills are not bundled or covered by that license; see [third-party notes](THIRD_PARTY.md).
