---
name: token-discipline
description: "Spend fewer credits on a coding session. Use when starting work, planning a fix, or the user asks to use fewer tokens, credits, or a cheaper model."
---

# Token discipline

Keep each session to one task. Every turn re-sends the conversation so far, so a long session that plans, edits, and deploys usually costs more than a few short ones.

Saving tokens never means skipping a safety check, guessing at an API, or leaving a change untested.

Before reading code:

- Use the file the user named. If they didn't name one, run one targeted search for the function, class, or error text. If that doesn't find it, ask.
- Do not read generated or third-party files: `node_modules`, `vendor`, lock files, minified bundles, or build output such as `dist` and `public/build`. The exception is a bug that is in one of them.
- Read the function, not the file, when the file is long.

Model choice:

- You can't switch the model yourself. When a different one would fit better, say so once and let the user change it with `/model`.
- Suggest a faster model for small, well-defined fixes.
- Suggest a stronger model for planning, hard bugs, and security work.

Checks:

- Run the smallest check that covers the change, such as one test file or a linter on the changed files. Leave the full suite to CI if the project has it.
- Do not re-run a check that just passed unless the code it covers has changed.
- Batch questions. One message with three questions is cheaper than three round trips.

Context:

- Keep always-on instructions such as `CLAUDE.md` short. Put facts that apply to one part of the project in a path-scoped rule under `.claude/rules/`.
- When the thread gets long, offer a short handoff note: the goal, the files, the decisions made, and the next step. The user can start a new session with that instead of pasting the old thread.

Ask well (tips to pass on to the user):

- Name the file, the problem, and what done looks like: "In `header.php`, the menu overlaps the logo under 600px. Fix only that."
- Paste the exact error, not a description of it.
- Say what not to touch.

Handoff note, when you offer one:

```text
Goal:
Files:
Done so far:
Decided:
Next step:
How to check it:
```
