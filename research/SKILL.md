---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.
---

Spin up the **`executor` agent** to do the research, so you keep working while it reads. Start it with a fresh context window.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.

Every research output produced through this skill — the agent's file and anything you write up yourself — is saved to the central research store `C:\GitHub\Projekte\research\`: one Markdown file per research, filename in kebab-case naming the topic. Research notes don't go into project-local folders.
