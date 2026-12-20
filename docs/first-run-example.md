← [Back to README](../README.md) · [Browser Guide](use-in-browser.md) · [Example Start](../examples/fictional-start.md) · [Verification](verification.md) · [CLI Guide](../skills/career-record/references/cli.md)

# What your first chat should look like

These made-up examples were compared with the `get-started` instructions and record contract. They are **not** real ChatGPT or Codex chat transcripts. The full starter message has 97 characters:

> Start my Career Engine. Explain what it does, check what I already have, and guide my first step.

## 1. Starting from a blank page

The chat has no career records, attachments, or earlier chats to read. A good first reply could be:

> Let’s build your Career Engine. It keeps your verified profile and preferences, resume, portfolio evidence, writing voice, and application tracker. I can help find and assess opportunities, tailor applications, draft outreach and LinkedIn or X writing, and prepare interviews.
>
> I don't have a career record available in this conversation, so I can't report verified progress yet. A ChatGPT Project can keep related chats together where available; your portable records can travel to another agent.
>
> Do you have a resume or profile you'd like to import?

The reply asks one question. It does not claim to read files or chats it cannot access. If the AI can read a new, empty `state.json`, it can report the real zero counts and name that file.

## 2. Starting with a resume

A made-up resume says Avery Chen studied computer science and built a Python CSV validator. There is no `state.json`.

The AI should name the attachment and label its claims as **drafts**. It should not invent a progress count. It can ask a useful question, such as: “Which parts of the validator did you build yourself?” It should not ask Avery to repeat the already stated course or invent a result. When the user confirms a claim, the AI saves its source and evidence type. Only then can it consider the related checklist item for review.

## 3. Starting with a job description

A made-up trainee job description asks for Python and AWS. The chat has no profile or resume.

The AI should list those requirements and any application steps. It should label missing salary and deadline details “not stated.” It cannot judge personal fit yet. If needed, it can ask: “Do you have a resume or project record I can use to assess your fit?” It does not force profile setup first or add AWS to a resume. A pasted JD does not establish that the opening is live.

These examples show what the instructions ask the AI to do. They do not prove that a host will load the right skill, read the files, or give these replies. That needs a live test.
