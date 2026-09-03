---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS - not the current workspace.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Second Brain (before writing the handoff doc)

Check whether this session produced durable insights: decisions made, lessons learned, lasting project facts — not intermediate states or routine progress. If it did, run the second-brain ingest NOW (skill `second-brain`, Operation 1): raw snapshot + wiki page(s) + index.md/log.md in the vault. Skip the heavy graph update — the weekly maintenance task (Sunday 20:00) picks it up; note "Graph-Update: übernimmt Wochen-Task" in the vault log entry. In the handoff document, reference the ingested pages instead of duplicating their content, and suggest `graphify query "…"` as the entry point for the next session where useful. If nothing durable was produced, write one line in the handoff doc: "Second Brain: kein Update nötig."
