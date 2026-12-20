# Implementation map

Original skill-based package; no MCP server, backend, paid API, or lifecycle hooks.

1. Portable root manifest with OpenAI onboarding metadata and square SVG/PNG assets; Claude adapter; Claude and Codex marketplace files; Gemini extension manifest.
2. Ten focused skills: get-started, career-record, career-status, jobs, analyze-jd, build-application, portfolio, social-writing, outreach, interview-prep.
3. One shared record contract, six modules, explicit verification rules and dependency invalidation.
4. Python standard-library helper: initialize private records, record sourced facts, delete or tombstone facts, review checklist items, track openings, render progress, export and import. JSON is authoritative; Markdown views are regenerated.
5. Blank Markdown templates plus wholly fictional fixtures. Allowlisted release ZIP excludes all private records.
6. Tests exercise state transitions, corrections, deletion, import guards, provenance, job deduplication, stale listings, packaging, and installation staging. Behavioral cases are reviewed separately from deterministic tests.
7. Document platform-specific setup with actual verification status; no public submission or deployment.

Source review: all 15 pages under the supplied Notion index were accessible on 2026-12-18. Requirements were synthesized, not copied. See sources.md.
