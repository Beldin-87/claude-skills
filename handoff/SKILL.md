---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Save to the temporary directory of the user's OS (`$TMPDIR`, else `/tmp`; `%TEMP%` on Windows) - not the current workspace. Before writing it, run the Second Brain triage below — it fixes the vault paths the doc will reference.

Directly below the doc header (see "Session name and start prompt"), state the date and time you wrote the document, and tell the next agent that every claim was true then but may have moved on: check any state (branches, PRs, issues) before acting on it.

Include a "suggested skills" section in the document, naming which skills the next agent should call the Skill tool for.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords, or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc accordingly.

## Session name and start prompt

The next session's title is derived from its first prompt, so the work topic must come first — not "Handoff" or the project name.

1. **Pick a session name**: 3–6 words in German, naming the concrete work of the next session (ticket number + topic where one exists), e.g. "Ticket 08 Options-Übernahme Stände" or "Fenster Pos 595 Klärung". No "Handoff", no "Weiterarbeit", no generic project name alone.
2. **File name**: `handoff-<yyyy-mm-dd>-<slug-of-session-name>.md` in the temp directory.
3. **Doc header**: the first line of the doc is `# <Session name>`, followed by the project name as a subtitle.
4. **Deliver a start prompt** to the user in a code block, ready to paste as the first message of the new session. It starts with the session name, then the instruction, e.g.:

   ```
   Ticket 08 Options-Übernahme Stände — lies zuerst <absolute path of handoff doc> und mach dort weiter.
   ```

   Add one line below it: if the title still doesn't fit, `/rename <Session name>` in the new session sets it explicitly.

## Second Brain — ingest runs in parallel

The vault ingest runs in a background `executor` while you write the handoff doc, so the user gets the doc without waiting for the vault.

1. **Triage.** Did this session produce durable insights — decisions made, lessons learned, lasting project facts (not intermediate states or routine progress)? If not, plan the line "Second Brain: kein Update nötig." for the doc and skip the rest of this section.
2. **Fix the targets.** Call skill `second-brain` (vault path, Operation 1) and read the project's section of the vault's `index.md` (grep the project prefix rather than loading the whole file). Done when the absolute raw snapshot path and the wiki page path(s) are fixed, each marked *new* or *update*. These paths are the **contract** between doc and ingest; both use them verbatim.
3. **Dispatch, then write — in the same turn.** Spawn `executor` (`model: "sonnet"`, `run_in_background: true`) with the ingest briefing, then write the handoff doc right away. The doc references the target pages instead of duplicating their content, names the `index.md` entries or wiki pages the next session should read first, where useful, and carries a status line: "Second Brain: Ingest läuft im Hintergrund → <raw path>, <wiki path(s)>. Ohne Bestätigung in dieser Session: nächste Session zieht skill `second-brain`, Operation 1 mit genau diesen Pfaden nach." The executor has no access to this conversation, so the briefing carries the material itself:
   - Auftrag: skill `second-brain`, Operation 1 — raw snapshot + wiki page(s) + `index.md`/`log.md` (step 4 there covers the log entry).
   - Wozu: durable knowledge for future sessions; the handoff doc already references these pages.
   - Material: the durable insights, each with its reasoning and the artifacts it came from (paths, commits) — written out in full, redacted like the doc.
   - Constraints: the target paths from step 2 verbatim, each marked *new* or *update* — if `index.md` suggests a better-fitting page, keep the paths and report the deviation; project prefix `<projekt>-` and tag `#projekt/<name>` named concretely; existing raw files stay untouched; sensitive data stays out — when in doubt, leave the insight out and name it in the report (the executor cannot ask back).
   - Akzeptanzkriterien: wiki page(s) with frontmatter, `[[links]]` and footnotes to the raw source; raw snapshot at the given path; `index.md` lists the page(s); `log.md` has today's entry.
4. **Deliver.** Name the handoff doc path to the user as soon as it is written, plus one line: the ingest is still running and the session stays open until it is confirmed.
5. **Confirm.** When the executor reports, check the report against the acceptance criteria and spot-check that the target files exist, then set the doc's status line to "Second Brain: eingepflegt → <paths>" and confirm to the user in one line. On failure: name what is missing, update the status line to say so (the rerun instruction stays), and offer a rerun.
