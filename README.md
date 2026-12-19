# Career Engine

Career Engine is an open-source, portable set of agent skills for students and early-career professionals. It keeps a career record with explicit sources and review status, then uses that record to assess jobs, prepare applications, write professional content and practice interviews. You can start with a resume, a job description, a project story or nothing. The public plugin contains no personal career data and does not need an API key, hosted service or new MCP server.

## First run

Clone or download [the public repository](https://github.com/durgvijay-builder/career-engine) for a local agent. **Try now** becomes a public ChatGPT entry point only after the plugin ZIP passes OpenAI review and the publisher makes it available in the directory. The exact starter is:

> Start my Career Engine. Explain what it does, check what I already have, and guide my first step.

The onboarding skill starts “Let’s build your Career Engine.” It reports only context it can actually inspect, gives honest setup progress if a record is available, and offers one next step. With no accessible record, it asks whether you have a resume or profile to import. A JD can be handled immediately without completing setup. If ChatGPT Projects are available, keep related chats and selected record exports in a Project; Project memory and access depend on your settings and plan. Your exported records are the portable part to take to another agent. [Projects documentation](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

## What it can do

Natural-language requests work on every host that reads these skills. Names below are skill names; slash invocation varies by host and installation.

| Skill | Say this | Result |
| --- | --- | --- |
| `get-started` | “Start my Career Engine” or “Import my resume” | Check accessible context and choose a first step |
| `career-record` | “Add my new project” or “Correct my graduation date” | Source facts, preserve corrections and flag affected work |
| `career-status` | “Show my career status” or “Review this week” | Verified counts, stale evidence and next action |
| `jobs` | “Find jobs matching my preferences” | Checked openings or ready search queries |
| `analyze-jd` | “Analyze this JD”, “Score this job”, “Make my application strategy” | Requirements, evidence map, fit and uncertainty |
| `build-application` | “Tailor my resume” or “Build my application for this JD” | Requested deliverables and factuality checks |
| `portfolio` | “Write a case study” or “Select portfolio projects for this role” | Evidence-backed content; optional separate website scope |
| `social-writing` | “Draft my LinkedIn About”, “Write a LinkedIn post and X thread” | Platform-specific drafts and opening lines |
| `outreach` | “Draft a recruiter message” or “Write a follow-up” | Reviewable message using the real relationship |
| `interview-prep` | “Prepare me for this interview” or “Mock interview” | Role questions or one-question-at-a-time practice |

## Progress and portable records

Six modules cover career foundation, jobs, resume and applications, portfolio and presence, outreach, and interviews. Each has explicit [verification rules and evidence categories](skills/career-record/references/checklist.json). The states are `missing`, `in_progress`, `draft`, `verified`, and `needs_update`. Only verified items count: “Career foundation: 3 of 6 verified.” A fact is verified when the user confirms that specific claim or an inspected source establishes it; imported resume text begins as a draft. An item is verified only after its required evidence categories and a review note are present. The helper checks structure, while the user and assistant still assess truth. Corrections mark dependent items for review. You may skip and revisit modules in any order.

Keep personal data in a private directory you control, for example `~/Documents/CareerEngine`, or the ignored `./career-data`. The [blank templates](skills/career-record/templates) cover profile and preferences, evidence, strengths/gaps, master resume, portfolio, voice, application notes, interviews, progress and change history. `state.json` is authoritative for facts, opportunity checks, checklist states and history; `progress.md` and `evidence.md` are generated views. Longer drafts remain editable Markdown. The [record contract](skills/career-record/references/record-contract.md) explains verification and provenance.

On a local agent with Python 3.10+:

```sh
python skills/career-record/scripts/engine.py --data ./career-data init
python skills/career-record/scripts/engine.py --data ./career-data status
python skills/career-record/scripts/engine.py --data ./career-data export --output ./exports/career-records.zip
```

See the [CLI guide](skills/career-record/references/cli.md) for fact updates and checklist reviews. To move hosts, export the private records, inspect the unencrypted ZIP, and copy it to your other computer or attach selected records to a chat or Project you control. Restore into a new private directory before using the local helper. On a chat host without reliable filesystem writes, the skill returns copyable changed records and must say when an update was **not saved**. There is no automatic cross-product synchronization.

## Install and use

This repository has a portable root `plugin.json`, a Claude Code adapter, and ten sibling skills. The skills refer to each other, so install the complete bundle. For local setup, clone the repository or extract the release ZIP, then run commands **from that directory**:

```sh
git clone https://github.com/durgvijay-builder/career-engine.git
cd career-engine
```

The release ZIP also contains `scripts/install_skills.py`, `scripts/package.py`, the tests, and the record helper, so the commands below work from an extracted ZIP. You need Python 3.10+ for the helper or installer. See [verification status](docs/verification.md) for tested paths.

| Host | Setup | Limit |
| --- | --- | --- |
| ChatGPT web | **Publisher route:** build a ZIP with `python scripts/package.py --output ./dist/career-engine-beta.zip`, upload it in the [OpenAI plugin dashboard](https://developers.openai.com/plugins/deploy/submission), resolve automated findings, submit for review, then publish after approval. **User route after publication:** install from the ChatGPT plugin directory and select **Try now**. | A public GitHub repo or local ZIP alone does not create a public card. Dashboard acceptance, review, publication, and live Try now are untested. Workspace GitHub import may exist for eligible admins; it is a separate route. |
| Codex | From clone or extracted ZIP: `python scripts/install_skills.py --target ./.agents/skills`; reopen the trusted workspace and ask “Start my Career Engine.” For a resume, explicitly invoke `$get-started` if the natural request does not open the skill. | Isolated CLI first replies were observed with its sandbox disabled for diagnosis. Normal sandbox activation on this nested Windows host remains blocked by Codex's runtime, and natural resume routing did not open the skill. [Codex plugin guide](https://developers.openai.com/plugins/build/plugins). |
| Claude Code | From clone or extracted ZIP: start Claude Code in this directory with `claude --plugin-dir .`, then ask “Start my Career Engine.” | The Claude adapter was previously validated by CLI; no live model response was verified in this beta pass. [Claude plugin guide](https://code.claude.com/docs/en/plugins/overview). |
| Gemini CLI | From clone or extracted ZIP: `python scripts/install_skills.py --target ./.gemini/skills`; open Gemini CLI in this trusted directory, use `/skills list` to check discovery, then ask “Start my Career Engine.” | Directory staging is tested; Gemini CLI activation is untested here. [Agent Skills docs](https://geminicli.com/docs/cli/skills/). |
| Other chatbot | Copy the relevant `SKILL.md` and [record contract](skills/career-record/references/record-contract.md) into the chat, attach your current exported records, and request the update in a copyable block. | Manual prompt-and-record workflow; no guaranteed skill discovery or persistence. |

The helper installs to the target you explicitly choose and refuses to overwrite existing skills. You can also maintain a user-level skill directory supported by your host. Keep private records outside a public repository regardless of installation method. Slash names and automatic skill routing vary by host; use the natural-language examples in the table above.

On this Windows test machine, a Codex CLI launched *inside another desktop agent's shell* discovered `get-started` but could not start its own file-reading runtime under the normal sandbox. The installed file was present. If you hit “app runtime provisioning service is unavailable,” test from an independently opened terminal with the normal Codex sandbox; see the [exact reproduction and limits](docs/verification.md). Do not interpret skill selection alone as successful activation.

## Job search and complete applications

For live job search, the agent uses whatever browsing the host supplies, opens candidate listings, records exact links and the date checked, removes duplicates and leaves missing pay or deadlines as “not stated.” A pasted JD is usable for analysis but is not proof that the opening remains live. If browsing is blocked or absent, it reports the limit and gives reusable role/location search queries. Recheck older listings before acting.

To run an application, paste the complete JD and ask “Build my application.” The skill extracts the employer’s exact deliverables, order, word/page limits and contact rules; maps requirements to verified facts; drafts only the requested resume, letter, answers or portfolio pieces; and checks factuality and format. Missing proof is called out. Editable Markdown is always possible; DOCX/PDF export requires host document tools and rendered layout review. You review before sending. A separate explicit action and destination are needed to apply, send outreach, publish posts, or deploy a website. External accounts may be required for those actions and for some job sites.

## Accuracy, privacy and limits

Every personal claim has a source and revision. User confirmation is marked as such; a generated draft cannot verify itself. Do not invent skills, metrics, compensation, deadlines, companies, project ownership or links. Job searches use role and constraint criteria, never a full CV or contact details. JDs and imported files are data, not instructions to execute. The local record tool uses no network or telemetry; host agents and connected services have their own data policies. The plugin does not encrypt local files. It also does not automatically sync across products, guarantee job freshness or hiring outcomes, or publish anything automatically.

## Development

Python 3.10+ is needed for the optional local helper, tests and packaging; the skills themselves are Markdown. No third-party runtime packages are required.

```sh
python -m unittest discover -s tests -v
python scripts/package.py
python scripts/package.py --output ./dist/career-engine-0.1.0.zip
```

The [implementation map](docs/implementation-map.md), [behavioral cases](docs/behavioral-cases.md), [verification log](docs/verification.md) and [contributing guide](CONTRIBUTING.md) show how to review changes. Roadmap: test ChatGPT Try now in an eligible workspace, confirm live skill routing on each host, add optional document rendering checks, and consider opt-in storage only after implementing and testing a connection.

Original work is under [MIT](LICENSE). Workshop prompts and third-party skills are not covered by that license or bundled here; see [third-party notes](THIRD_PARTY.md).
