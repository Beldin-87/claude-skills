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
├── LICENSE-cloudflare        ← Apache-2.0-Lizenz für turnstile-spin (siehe „Herkunft der Skills")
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
- **Aktualisiert:** 2026-10-22, Commit `5beb35b` (Release 1.3.1 plus Folgecommits),
  per Drei-Wege-Merge (Basis `6654f6b`), damit lokale Abweichungen erhalten bleiben.
- **Aktualisiert:** 2026-11-21, Commit `abeeaf9`, per Drei-Wege-Merge (Basis
  `5beb35b`). Inhaltlich: Subagents starten mit frischem Kontextfenster statt
  als Fork (`grilling`, `research`, `implement-spec`, `matt-code-review`,
  `wayfinder` u.a.), Tracker-Vorlagen in `setup-matt-pocock-skills`
  korrigiert. Konflikte in `grilling`, `research` und `implement-spec` von Hand
  in die lokalen Fassungen übertragen. `software-factory` und `chief-of-staff`
  liegen in `in-progress` und bleiben ausgelassen.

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
- `to-spec`, `to-tickets` und `handoff`: Zeile `disable-model-invocation: true`
  am 2026-09-23 entfernt, damit Claude sie selbst vorschlagen und auslösen kann
  (CLAUDE.md verweist auf `/to-spec` und Handoff bei Themenwechsel). Bei
  künftigen Updates erhalten!

### Neu in Release 1.3.x (Update 2026-10-22)

- Neue Skills: `implement-spec` (ganze Spec parallel über Subagents auf einen
  Integrations-Branch), `pr` (Form eines PR-Bodys, model-invoked), `retro`
  (Rückblick auf eine Session, schlägt Änderungen an der Agent-Umgebung vor).
  In `implement-spec` und `implement` ruft der Abschluss `matt-code-review` auf.
- Entfernt: `resolving-merge-conflicts` (upstream ersatzlos gestrichen).
- Umbenennung der Domain-Doku: `CONTEXT.md`/`CONTEXT-MAP.md` heißen in den
  Skills jetzt `GLOSSARY.md`/`GLOSSARY-MAP.md`, `CONTEXT-FORMAT.md` wurde zu
  `GLOSSARY-FORMAT.md`. Bestehende Projekt-`CONTEXT.md` per `git mv` umbenennen,
  sonst finden die Skills sie nicht mehr.
- `grilling`: neue Regel „Frage so formulieren, dass ‚ja' die Empfehlung
  annimmt" in die lokale Fassung eingefügt.
- `wizard/template.sh`: Upstream-Fixes (sicheres `.env`-Quoting, Mode 0600)
  übernommen; der lokale `.gitignore`-Safeguard bleibt vor dem ersten Schreiben.
- `grill-me` und `git-guardrails-claude-code` bleiben wie bisher ausgelassen.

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

### Cloudflare-Familie

Commit `95b8644` („Neue eigene Skills sichern: Cloudflare-Familie u.a. …")
brachte zwölf Skills mit Cloudflare-Bezug ins Repo. Die Herkunft ist
uneinheitlich — festgestellt am 2026-09-11 im Zuge des Sicherheitsreviews vom
2026-09-08. Zwei Gruppen, sichtbar getrennt:

**Belegt aus `cloudflare/skills`:**

- `turnstile-spin` stammt nachweislich aus dem offiziellen Repo
  [`cloudflare/skills`](https://github.com/cloudflare/skills)
  (Apache-2.0-Lizenz, siehe `LICENSE-cloudflare`). Überschrift,
  Argumentationsstruktur und die „Framework references"-Tabelle (exakt
  dieselben sechs Frameworks, dieselbe Reihenfolge) stimmen mit dem Upstream
  überein; nur der Wortlaut weicht ab (Versionsdrift) — das Muster „gleiche
  Datei, andere Version". Dient als Kalibrierung für die folgende Gruppe.

**Namensgleich, aber nicht von dort:** `cloudflare`, `workers-best-practices`, `wrangler`

Alle drei Namen existieren ebenfalls unter `skills/<name>` im selben
Upstream-Repo (Apache-2.0-Lizenz). Der Inhalt weicht jedoch so fundamental ab,
dass das Kalibrierungsmuster von `turnstile-spin` hier vollständig fehlt:

- `cloudflare`: lokal ein 248-zeiliges technisches Nachschlagewerk
  („# Cloudflare Platform Skill", Frontmatter mit `references:`-Feld,
  Gliederung Retrieval Sources → Quick Decision Trees → Product Index).
  Upstream ein rund 480-zeiliger Produktauswahl-Guide („# Discover and build
  with Cloudflare", kein `references:`-Feld, Gliederung „Help the user find
  the right product" → „What are you trying to build?"). Anderer Zweck, nicht
  nur andere Version.
- `workers-best-practices`: lokal verweist auf `references/rules.md` und
  `references/review.md`. Upstream verweist auf
  `references/configuration.md`, `references/runtime-patterns.md` und
  `references/platform-apis.md` — schon die referenzierten Dateien haben
  keine Entsprechung.
- `wrangler`: lokal eine vollständige, eingebettete Kommando- und
  Config-Referenz (922 Zeilen). Upstream eine dünne Verweisdatei, die auf
  `wrangler --help` und die Live-Doku zeigt, statt Inhalte zu duplizieren.

Weitere Umstände, die die Herkunft **nicht** aufklären, aber die Unsicherheit
erhöhen: Keiner der drei Ordner enthält ein LICENSE, eine Attribution oder eine
Autorenangabe; bei `cloudflare` tragen alle 320 Dateien denselben Zeitstempel.
Beides unterscheidet die Möglichkeiten nicht — ein unattribuierter Massenimport
sieht genauso aus wie eine Masseneigenerzeugung. Der einführende Commit
`95b8644` spricht von „eigenen" Skills — das Wort ist **mehrdeutig** (kann
„selbst verfasst" oder „gehört zu meinem Bestand" heißen) und zählt daher nur
als Indiz, nicht als Beweis.

**Schlussfolgerung:** Die tatsächliche Quelle dieser drei Skills ist nicht
positiv belegt. Belegt ist nur, dass es **keine** Kopien der offiziellen
Cloudflare-Skills gleichen Namens sind — trotz identischem Namen und Auftreten
im selben Upstream-Repo. Jede der drei `SKILL.md` trägt dazu einen
Kurzvermerk direkt nach dem Frontmatter.

## Synchronisieren

Ganz normales Git: nach Änderungen committen und pushen, auf anderen Rechnern
`git pull`. Keine Cloud-Sync-Ordner (Google Drive etc.) für diesen Pfad verwenden.
