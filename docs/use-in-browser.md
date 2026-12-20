# Use Career Engine in a browser

Career Engine keeps a checked career profile and uses it to find opportunities, tailor applications, write portfolio and social content, draft outreach, and prepare for interviews. You can start with a resume, a job description, one project, or nothing. There is no numbered course to finish first.

There are three ways to use it:

- **Install from a GitHub URL** when the repository is public and the host supports marketplace import.
- **Install from a ZIP** when the host allows plugin archive upload.
- **Try it without installing** by pasting the starter message below into a normal chat. This is a manual preview. It does not install the ten skills or give the chat durable file storage.

A GitHub source-code ZIP and a plugin installation ZIP are different files. GitHub-URL installation requires the repository to be public.

## Which clients support GitHub-URL installs

| Client | GitHub URL marketplace | ZIP upload | Starter prompt |
| --- | --- | --- | --- |
| Claude Web / Cowork | Yes. Add marketplace `https://github.com/durgvijay-builder/career-engine`. | Yes, Claude release ZIP. | Yes, if install is unavailable. |
| Claude Code | Yes. `/plugin marketplace add durgvijay-builder/career-engine`. | Folder or ZIP with `--plugin-dir`. | Not needed after install. |
| Codex | Yes. `codex plugin marketplace add durgvijay-builder/career-engine`. | Local checkout or extracted ChatGPT ZIP. | Optional. |
| ChatGPT Web | Workspace admins can import the GitHub marketplace. Individual web upload is ZIP-based where enabled. | ChatGPT release ZIP, where the account allows it. | Yes, if plugin install is unavailable. |
| Gemini CLI | Yes. `gemini extensions install https://github.com/durgvijay-builder/career-engine`. | Local path install. | Optional. |
| Other chatbots | Usually no. | Usually no. | Yes. Use the starter below and Markdown records. |

Live results for these routes are listed in [verification](verification.md). A documented install path is not a claim that this repository has already been uploaded or activated on that host.

## ChatGPT on the web

**If Career Engine appears in the plugin directory:** Open **Plugins**, find **Career Engine**, select **Install**, then use **Try now** or say “Start my Career Engine.” The public listing is not live yet.

**If you have the [Career Engine ChatGPT plugin ZIP](https://github.com/durgvijay-builder/career-engine/releases) and your account allows archive upload:** Open **Plugins** on ChatGPT web, select **Add → Upload plugin archive** (or **Add ZIP file**), choose the ZIP, and start a conversation with Career Engine. This is a personal copy; it will not update automatically when GitHub changes. The option depends on your account or workspace. This ZIP import has not been tested live. [ChatGPT plugin help](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt)

**Workspace admins:** In Admin → Plugins, import the marketplace from `https://github.com/durgvijay-builder/career-engine`. The repository provides `.agents/plugins/marketplace.json` and `.claude-plugin/marketplace.json`. Workspace import has not been tested live. [GitHub marketplace import help](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github)

**If neither option is available:** Use the [no-install starter](#try-it-in-any-chat) below. Optionally create a private ChatGPT **Project** named Career Engine, keep related chats there, and add your selected career files as Project sources. Project memory and file access depend on settings; check what the assistant can actually read. [ChatGPT Projects help](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

## Claude on the web and in Cowork

**GitHub marketplace, once the repository is public:** Open **Customize → Plugins → Add marketplace** and enter `https://github.com/durgvijay-builder/career-engine`. Install Career Engine from that marketplace. This route uses `.claude-plugin/marketplace.json`. It has not been tested live.

**If you have the [Claude-compatible Career Engine ZIP](https://github.com/durgvijay-builder/career-engine/releases):** In Claude, open **Customize → Plugins → Add → Upload plugin** (the names may differ), select the Claude ZIP, and check that the skills appear. In a chat, type `/` or use **+** to look for a skill, or say “Start my Career Engine.” Use the Claude-specific archive produced by `python scripts/package.py --claude-output ./dist/career-engine-claude.zip`, not the ChatGPT ZIP. Claude web upload has not yet been tested. [Claude plugin help](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)

**If upload is unavailable or rejected:** Use the [no-install starter](#try-it-in-any-chat). A private Claude **Project** can hold your current profile and other selected records in its knowledge base. A chat answer alone is not guaranteed to become a project knowledge file; update the file when facts change. [Claude Projects help](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

## Try it in any chat

Paste this as your first message in ChatGPT, Claude, Gemini, Grok, or another chatbot. Add a resume, a job description, or a project description if you have one.

```text
Start my Career Engine. Help me build a reusable, truthful career profile and use it for jobs, applications, portfolio work, professional writing, outreach, and interview practice.

First, explain briefly what you can help with. Read only the information I provide in this chat and any files you can actually access. Do not claim to know my past chats or verify imported resume claims without checking with me. You can start with a resume, a job description, one project, or a blank profile. Ask one useful next question.

Keep a clear distinction between confirmed facts, unverified claims, and drafts. For each finished step, tell me what you used, what still needs confirmation, and what I should save for the next chat. If you cannot save files, return a copyable Markdown update and say it was not saved. Do not say that a message was sent, a job was applied to, or a post was published unless I explicitly request and complete that action.

For LinkedIn or X writing, use a specific opening hook and my actual voice, or a plain provisional voice if you have no examples. Avoid stock AI phrases. Do not add em dashes or emojis unless I ask for them. Keep LinkedIn posts under 3,000 characters and each ordinary X post or thread segment under 280 characters, including numbering, links, hashtags and line breaks. If you cannot count reliably, draft well below those limits and tell me to check the platform composer. Follow any shorter word limit I give you.
```

This manual prompt is a preview of the approach. It does not load all ten skills, the checklist, or the local record engine. If you later install the plugin, share your latest records with it rather than expecting automatic synchronization.

## What to ask next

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

For live job checks, your chatbot needs browsing access; otherwise it should give you search queries and say it did not verify openings. Missing pay or deadlines stay “not stated.” Website building, document export, sending, and publishing require the appropriate host tools and your separate request.

LinkedIn's [post guidance](https://www.linkedin.com/help/linkedin/answer/a528176) gives a 3,000-character limit. X's [posting guidance](https://help.x.com/en/using-x/how-to-post) gives a standard 280-character limit; X may weight links and Unicode differently from a simple character count. A browser draft should be checked in the platform composer before posting. The installed `social-writing` skill includes an offline length checker for hosts with Python.

## Keep your records between chats

A Project is a useful place for related conversations, but the portable record is a file you control. Ask the assistant for a copyable Markdown profile, evidence notes, and progress update, save them privately, and provide the latest version when you switch hosts or start a chat that cannot see them. Never upload a private record to the public Career Engine GitHub repository. The local plugin can maintain `state.json` and generated views when it has filesystem and Python access; a browser-only chat may return text for you to save instead. To restore a previous Career Engine ZIP on a host with Python, use the `import` command in the [CLI guide](../skills/career-record/references/cli.md).
