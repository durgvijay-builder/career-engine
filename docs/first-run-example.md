# First-run walkthroughs (manual instruction review)

These fictional scenarios were checked against `skills/get-started/SKILL.md` and the record contract. They are **not** transcripts from live ChatGPT or Codex activation. The starter prompt is 97 characters:

> Start my Career Engine. Explain what it does, check what I already have, and guide my first step.

## Blank entry

Accessible context: no career records, attachments, or prior chats. A suitable first reply is:

> Let’s build your Career Engine. It keeps your verified profile and preferences, resume, portfolio evidence, writing voice, and application tracker. I can help find and assess opportunities, tailor applications, draft outreach and LinkedIn or X writing, and prepare interviews.
>
> I don't have a career record available in this conversation, so I can't report verified progress yet. A ChatGPT Project can keep related chats together where available; your portable records can travel to another agent.
>
> Do you have a resume or profile you'd like to import?

This makes no claim about unavailable files or memory and asks one question. If the agent can read an empty initialized `state.json`, it can instead report the actual zero counts and identify that file.

## Existing resume entry

Accessible context: an attached fictional resume says Avery Chen studied computer science and built a Python CSV validator. No `state.json` is available. A suitable reply identifies the attachment by name, says its claims are imported **drafts**, avoids a fabricated progress count, and asks one material question such as: “Which parts of the validator did you build yourself?” It should not ask Avery to repeat the already stated course or invent a result. When the user confirms a claim, the agent records its source and evidence category before considering an item for review.

## JD-first entry

Accessible context: a pasted fictional trainee JD requires Python and AWS, but no profile or resume is available. A suitable reply extracts those requirements and any stated application instructions, labels salary and deadline “not stated,” says personal fit is unknown, and asks one next question only if needed: “Do you have a resume or project record I can use to assess your fit?” It does not force profile setup first or add AWS to a resume. A pasted JD does not establish that the opening is live.

The walkthroughs check the instructions’ intended branches. Actual wording, skill selection, and file use remain unverified until a host successfully activates the skills.
