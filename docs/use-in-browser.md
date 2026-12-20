← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# Use Career Engine in your browser

Start with a resume, a job description, one project, or a blank page. Career Engine helps you keep a truthful profile and use it for jobs, applications, posts, outreach, and interviews. There is no course to finish first.

## 1. Choose how to start

- **Use a ZIP:** download the archive for your chatbot from [v0.2.0 Releases](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.0). Your account must support plugin uploads.
- **Use the GitHub URL:** this repo is public. If your host supports marketplace import, use `https://github.com/durgvijay-builder/career-engine`.
- **Use a starter message:** paste the [prompt below](#try-it-in-any-chat) into any chatbot. No install is needed. This previews the approach; it does not load the ten skills or give the chat lasting file storage.

Choose the ChatGPT ZIP for ChatGPT and the Claude ZIP for Claude. GitHub’s **Code → Download ZIP** is a source-code download, not a plugin installation archive.

### Check the options for your chatbot

| Client | GitHub URL marketplace | ZIP upload | Starter prompt |
| --- | --- | --- | --- |
| Claude Web / Cowork | Yes. Add marketplace `https://github.com/durgvijay-builder/career-engine`. | Yes, Claude release ZIP. | Yes, if install is unavailable. |
| Claude Code | Yes. `/plugin marketplace add durgvijay-builder/career-engine`. | Folder or ZIP with `--plugin-dir`. | Not needed after install. |
| Codex | Yes. `codex plugin marketplace add durgvijay-builder/career-engine`. | Local checkout or extracted ChatGPT ZIP. | Optional. |
| ChatGPT Web | Workspace admins can import the GitHub marketplace. Individual web upload is ZIP-based where enabled. | ChatGPT release ZIP, where the account allows it. | Yes, if plugin install is unavailable. |
| Gemini CLI | Yes. `gemini extensions install https://github.com/durgvijay-builder/career-engine`. | Local path install. | Optional. |
| Other chatbots | Usually no. | Usually no. | Yes. Use the starter below and Markdown records. |

These are documented routes. They have not all been tested live. Check the [verification report](verification.md) before choosing one.

## 2. Set up ChatGPT

### If your account has ZIP upload

1. Download `career-engine-chatgpt-v0.2.0.zip` from the [release page](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.0).
2. Open **Plugins → Add → Upload plugin archive** (sometimes called **Add ZIP file**).
3. Choose the ZIP. Start a chat with Career Engine and say `Start my Career Engine.`

The upload option depends on your account or workspace. This creates a personal copy; GitHub changes will not update it automatically. **We have not tested this ZIP upload live.** See [ChatGPT’s plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

### If you manage a workspace

Open **Admin → Plugins** and import `https://github.com/durgvijay-builder/career-engine`. The repo includes `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`. Workspace import has not been tested live. See [GitHub marketplace import help](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github).

### If neither option is available

Use the [starter message](#try-it-in-any-chat). You can also create a private ChatGPT **Project** called Career Engine and add selected career files as sources. Ask what files the chat can actually read; memory and access depend on settings. See [ChatGPT Projects help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

Career Engine is not yet listed in the public ChatGPT plugin directory. If a listing becomes available, you can use **Plugins → Career Engine → Install → Try now**.

## 3. Set up Claude or Cowork

### Option A: add the marketplace

1. Open **Customize → Plugins → Add marketplace**.
2. Enter `https://github.com/durgvijay-builder/career-engine`.
3. Install Career Engine from that marketplace.

This route uses `.claude-plugin/marketplace.json`. It has not been tested live.

### Option B: upload the Claude ZIP

1. Download `career-engine-claude-v0.2.0.zip` from the [release page](https://github.com/durgvijay-builder/career-engine/releases/tag/v0.2.0).
2. Open **Customize → Plugins → Add → Upload plugin**. Menu names may differ.
3. Choose the Claude ZIP and check that the skills appear. In a chat, use `/` or **+** to find a skill, or say `Start my Career Engine.`

Use the Claude archive, not the ChatGPT archive. Developers can build it with `python scripts/package.py --claude-output ./dist/career-engine-claude.zip`. Claude web upload has not been tested live. See [Claude plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude).

### If upload is missing or fails

Use the [starter message](#try-it-in-any-chat). A private Claude **Project** can hold your profile and selected records. A chat reply may not be saved as a project file, so update those files yourself when facts change. See [Claude Projects help](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects).

## Try it in any chat

Copy this into ChatGPT, Claude, Gemini, Grok, or another chatbot. Add a resume, job description, or project if you have one.

```text
Start my Career Engine. Help me build a reusable, truthful career profile and use it for jobs, applications, portfolio work, professional writing, outreach, and interview practice.

First, explain briefly what you can help with. Read only the information I provide in this chat and any files you can actually access. Do not claim to know my past chats or verify imported resume claims without checking with me. You can start with a resume, a job description, one project, or a blank profile. Ask one useful next question.

Keep a clear distinction between confirmed facts, unverified claims, and drafts. For each finished step, tell me what you used, what still needs confirmation, and what I should save for the next chat. If you cannot save files, return a copyable Markdown update and say it was not saved. Do not say that a message was sent, a job was applied to, or a post was published unless I explicitly request and complete that action.

For LinkedIn or X writing, use a specific opening hook and my actual voice, or a plain provisional voice if you have no examples. Avoid stock AI phrases. Do not add em dashes or emojis unless I ask for them. Keep LinkedIn posts under 3,000 characters and each ordinary X post or thread segment under 280 characters, including numbering, links, hashtags and line breaks. If you cannot count reliably, draft well below those limits and tell me to check the platform composer. Follow any shorter word limit I give you.
```

This prompt is a manual preview. It does not load the ten skills, checklist, or local record tool. If you install the plugin later, give it your latest saved records. Nothing syncs automatically.

## 4. Ask for the help you need

| Goal | Example message |
| --- | --- |
| Build your profile | “Here is my resume. Extract a draft career profile and ask what needs confirmation.” |
| Correct or delete a fact | “Correct my graduation date” or “Delete that outdated fact and keep the history.” |
| Check progress | “What do we know, what is still a draft, and what should I do next?” |
| Find jobs | “Find current backend internships in Pune that fit my preferences. Include source links and the date checked.” |
| Compare jobs | “Compare these openings in a table: fit, proof, gaps, deadline, pay, location, and tradeoffs.” |
| Understand a JD | “Here is the full job description. Map requirements to my confirmed evidence and gaps.” |
| Tailor an application | “Use this JD and my confirmed profile to tailor my resume. Do not invent metrics.” |
| Build portfolio content | “Write a case study for this project, separating my contribution from the team's work.” |
| Write for LinkedIn or X | “Turn this project story into a LinkedIn post and a short X thread in my writing style, with two opening hooks.” |
| Contact someone | “Draft a short recruiter message based on this role and my relevant project.” |
| Prepare for interviews | “Ask me one question at a time for this role and give feedback after each answer.” |
| Debrief a real interview | “Debrief this interview: questions asked, what went well, weak spots, and follow-up actions.” |
| Export or import records | “Give me a copyable export of my records” or “Restore the records from this Career Engine ZIP.” |

Live job checks need browsing. Without it, ask for search queries; the chat should say it did not verify openings. Missing pay or deadlines should stay “not stated.” Building websites, exporting documents, sending messages, and publishing all need the right host tools and a separate request from you.

For social posts, check the final draft in the platform composer. [LinkedIn’s guidance](https://www.linkedin.com/help/linkedin/answer/a528176) lists 3,000 characters. [X’s guidance](https://help.x.com/en/using-x/how-to-post) lists 280 for standard posts. X counts some links and characters differently. The installed `social-writing` skill includes an offline checker for hosts with Python.

## 5. Save your records for next time

1. Ask for a copyable Markdown profile, evidence notes, and progress update.
2. Save them in a private folder or Project. Never put private records in the public Career Engine repo.
3. Share the latest version when you change hosts or start a chat that cannot see your files.

A Project keeps related chats together, but your saved file is the record you control. With Python and file access, the local plugin can update `state.json` and its readable views. A browser chat may only give you text to save yourself. To restore a Career Engine ZIP with Python, follow the [CLI guide](../skills/career-record/references/cli.md).
