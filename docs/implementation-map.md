← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# How Career Engine is built

Career Engine is a bundle of skills: Markdown instructions that an AI host can read. It has no MCP server, backend, paid API, or automatic lifecycle hooks.

## 1. Find the install files

The root `plugin.json` describes the package and includes OpenAI setup details. The repo also has Claude and Codex marketplace files, a Claude plugin file, and a Gemini extension file. Square SVG and PNG icons support these installs.

## 2. Find the ten skills

The skills are `get-started`, `career-record`, `career-status`, `jobs`, `analyze-jd`, `build-application`, `portfolio`, `social-writing`, `outreach`, and `interview-prep`.

They share one [record contract](../skills/career-record/references/record-contract.md). It defines six progress areas, evidence rules, and what needs review when a fact changes.

## 3. Save and update private records

The Python helper uses only the standard library. It can create records, save facts with sources, correct or delete facts, review checklist items, track jobs, and export or import records. Deleted facts keep their history. JSON is the main record; readable Markdown views are rebuilt from it.

## 4. Keep examples separate from private data

The repo includes blank Markdown templates and made-up examples. Release ZIPs include only approved public files. Private career records stay out of the package.

## 5. Check code and AI behavior separately

Tests check record changes, corrections, deletion, import safeguards, sources, duplicate jobs, stale listings, packaging, and local installation. [Behavior review cases](behavioral-cases.md) check how an AI should respond. Code tests alone cannot prove that a chatbot will load or follow a skill.

## 6. Check what is published and tested

The GitHub repo is public and [v0.2.1](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.1) is released. This does not mean it is listed in a host’s public plugin directory or has passed live install tests. See [verification](verification.md).

All 15 pages in the supplied Notion index were available on 18 December 2026. Their workflow ideas informed this project; their prompt text was not copied. See [sources](sources.md).
