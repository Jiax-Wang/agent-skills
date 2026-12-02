---
name: handoff
description: Write an engineering handoff that lets a colleague or agent take over a fix, experiment, or feature. Also use for an explicitly requested conversation handoff.
---

Write for the person taking over the work. For a fix, experiment, or feature, tell them what the project was trying to achieve, what was tried and why, what actually happened, what evidence they can inspect, and where to pick up. Follow the story of the work in the reader's language. Use the relevant conversation, changes, and verification records.

Save an engineering handoff in the project's established documentation location. Extend an existing record about the same work when suitable, respecting its write conventions. If the project has a manual, give the person closing the task a durable section link. For a request specifically to transfer conversation context, keep the compact session summary in the temporary directory of the user's OS (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows), unless the user specifies a destination.

Include a "suggested skills" section when the next agent will need a specific skill to continue.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the recipient will focus on and tailor the doc accordingly.
