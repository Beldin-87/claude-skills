# Claude Code – Globale Skills

Dieses Repo liegt auf jedem Rechner unter `~\.claude\skills\` und enthält
persönliche Skills, die in **allen** Projekten verfügbar sind.
Projektspezifische Skills gehören nicht hierher, sondern in
`<Projekt>\.claude\skills\` des jeweiligen Projekts.

## Struktur

**Wichtig:** Persönliche Skills unter `~/.claude/skills/` müssen **genau eine
Ebene tief** liegen – der direkte Ordnername ist der Aufrufname (`/ordnername`).
Claude Code sucht hier **nicht** rekursiv in Unterordnern; Kategorie-Ordner wie
`engineering/wayfinder/` würden dazu führen, dass die Skills **nicht gefunden**
werden. Deshalb liegen alle Skills flach im Root – Matts Kategorien nur zur
Orientierung im Abschnitt „Herkunft" dokumentiert.

```
skills\
├── README.md                 ← diese Datei
├── LICENSE-mattpocock        ← MIT-Lizenz der übernommenen Skills
└── <skill-name>\             ← ein Ordner pro Skill, Ordnername = /aufrufname
    └── SKILL.md
```

## Neuen Skill anlegen

Ordner mit `SKILL.md` erstellen. Minimal-Vorlage:

```markdown
---
name: mein-skill
description: Eine Zeile, wann Claude diesen Skill nutzen soll. Wird für die automatische Auswahl verwendet.
---

Hier steht die eigentliche Anleitung: Schritte, Regeln, Beispiele.
```

Wichtig:

- `name:` im Frontmatter muss dem Ordnernamen entsprechen.
- Die `description` entscheidet, ob Claude den Skill von selbst findet – konkret formulieren.
- Änderungen greifen ab der nächsten Claude-Code-Session.
- Am einfachsten: in Claude Code `/skill-creator` benutzen.

## Einrichtung auf einem neuen Rechner

```powershell
git clone <REPO-URL> "$HOME\.claude\skills"
```

Danach Claude Code (neu) starten – fertig.

## Herkunft der Skills

Die meisten Skills stammen aus [mattpocock/skills](https://github.com/mattpocock/skills)
(MIT-Lizenz, siehe `LICENSE-mattpocock`).

- **Erstübernahme:** 2026-07-05, Commit `272f99b` (flache Struktur).
- **Aktualisiert:** 2026-07-08, Commit `d574778` (Release 1.1.0).
- **Aktualisiert:** 2026-08-06, Commit `2ffb184` (Release 1.2.0).
- **Aktualisiert:** 2026-09-03, Commit `6654f6b` (Release 1.2.3).

Übernommen wurden Matts Kategorien `engineering`, `productivity` und `misc`
**komplett**, aber flach ins Root abgelegt (siehe „Struktur"). Ausgelassen:
`deprecated`, `in-progress` (experimentell) und `personal` (Matts eigener
Workflow).

Lokale Abweichungen von Matts Original:

- `code-review` heißt hier `matt-code-review` (Ordner + `name:` im
  Frontmatter), um nicht mit dem eingebauten `/code-review` von Claude Code
  zu kollidieren.
- `handoff/SKILL.md` hat einen zusätzlichen Abschnitt „Second Brain" (Ingest
  ins Obsidian-Vault vor dem Handoff-Dokument). Bei künftigen Updates
  erhalten!
- `grilling/SKILL.md`, `domain-modeling/SKILL.md` und
  `grill-with-docs/SKILL.md` wurden am 2026-09-08 auf Anthropics
  Prompting-Leitfaden für Claude Fable 5.1 überarbeitet
  (https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1):
  Lookup statt Gedächtnis, gebündelte Tool-Calls, Fortschrittszeilen,
  Format-Regeln positiv formuliert. `grilling` trägt zusätzlich die
  Human-in-the-Loop-Turn-Grenze: Eine gepostete Runde ist das Ergebnis des
  Turns und beendet ihn, denn jede Frage wartet auf die Entscheidung des
  Nutzers. Bei künftigen Updates erhalten!

### Neu in Release 1.2.3

- Keine neuen Skills in den übernommenen Buckets. `retro` und
  `implement-spec` sind neu, liegen aber in `in-progress` und werden
  weiterhin ausgelassen.
- Der Großteil des Diffs ist eine stilistische Überarbeitung: Matt hat alle
  Em-Dashes aus dem Repo entfernt (99 Dateien), inhaltlich ändert das nichts.
- `diagnosing-bugs`: neuer Abschnitt „Redact" — Secrets werden vor jedem
  gezeigten Kommando, Output und Artefakt geschwärzt, Loops laufen gegen
  Env-Vars.
- `wizard`: `template.sh` ohne `TOTAL_MINUTES` und Restzeit-Anzeige,
  Fortschritt zählt Stages.
- `matt-code-review`, `codebase-design`, `improve-codebase-architecture`:
  Subagent-Dispatch harness-neutral formuliert (läuft damit auch unter
  Codex).
- Skill-Aufrufe untereinander vereinheitlicht auf „call the Skill tool with
  `name`"; Skills rufen keine user-invoked Skills mehr auf.
- `domain-modeling`: Trigger feuert jetzt explizit bei CONTEXT.md-/
  ADR-Schreibvorgängen.
- `grilling`: Fragen einer Runde durch horizontale Linie getrennt.
- `wait-what`: folgt `CONTEXT-MAP.md` zur richtigen `CONTEXT.md`.
- `writing-for-agents`: `agents/openai.yaml` korrigiert (war unter Codex
  nicht modell-aufrufbar).

## Synchronisieren

Ganz normales Git: nach Änderungen committen und pushen, auf anderen Rechnern
`git pull`. Keine Cloud-Sync-Ordner (Google Drive etc.) für diesen Pfad verwenden.
