← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# Sources and research

Review date: 18 December 2026.

## 1. Where the workflow ideas came from

The supplied [Notion index](https://app.notion.com/p/43135454c1aa8033ad63c1a79c11fa64) and all 15 linked pages were read with the Notion tool. All were available. We used the workflow ideas, not the prompt text.

Key pages: [profile](https://app.notion.com/p/43135454c1aa80008d08dc332bf06ab0), [job workflow](https://app.notion.com/p/43735454c1aa8088befefe0217c7720f), [portfolio](https://app.notion.com/p/43735454c1aa801d99fcdecc72c4284a), [outreach and voice](https://app.notion.com/p/43735454c1aa8050a337f49ba9184b83), [workflow routing](https://app.notion.com/p/43735454c1aa804a90b9c99a39a5e444), [example application](https://app.notion.com/p/43735454c1aa801d9405cc4ace3b3a95). The other pages covered job search, SWOT, JD analysis, strategy, resume, LinkedIn, interview preparation and practice. The pages suggested a fixed setup order and assumed the AI could remember every chat. Career Engine lets you start anywhere. It records only what the host can actually read.

## 2. Platform instructions we checked

References: [OpenAI plugin packaging](https://developers.openai.com/plugins/build/plugins), [submission field reference](https://developers.openai.com/plugins/deploy/submission), [Agent Plugins schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json), [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), [Claude Code plugins](https://code.claude.com/docs/en/plugins/overview), [Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/).

The root `plugin.json` uses the portable schema and `extensions.com.openai` for presentation and onboarding. The documented starter limit is 128 characters per prompt. Icons must be square and at least 48 pixels; this package ships a 256×256 SVG and a 512×512 PNG.

## 3. Other projects we reviewed

We checked these projects’ structure, licenses, scripts, and dependencies. We did not reuse their code or prompts: [job search skills](https://github.com/artberri/job-search-skills) (MIT), [resume agent skills](https://github.com/vignzpie/resume-agent-skills) (MIT), [career superskills](https://github.com/ericgandrade/career-superskills) (repository unavailable at review), [social skills](https://github.com/inklate/social-skills) (MIT; repository includes package scripts), [Muse skills catalog](https://github.com/aicodedecode/awesome-muse-skills) (MIT; large catalog), [Edge skills](https://github.com/getedgehq/skills) (Apache-2.0; runtime/tooling repository).

We used `skills.sh` links to find the original repositories. Some individual skill files could not be opened. Nothing was copied or installed. This package includes no third-party executable.
