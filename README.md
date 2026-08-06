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

### Neu in Release 1.2.0

- Neue Skills: `wizard` (engineering, interaktive Bash-Wizards für manuelle
  Schritte), `to-questionnaire` und `wait-what` (productivity).
- Umbenennung: `writing-great-skills` → `writing-for-agents` (erweitert auf
  alle Dokumente für Agenten, inkl. AGENTS.md/CLAUDE.md).
- Größere Überarbeitungen: `wayfinder` (Research-Tickets parallel per
  Subagent), `prototype` (eine teilbare HTML-Datei, Wegwerf-Branches),
  `grilling` (rundenweise statt Frage-für-Frage), `ask-matt` (Router
  restrukturiert), `improve-codebase-architecture` (YAGNI-Filter).

## Synchronisieren

Ganz normales Git: nach Änderungen committen und pushen, auf anderen Rechnern
`git pull`. Keine Cloud-Sync-Ordner (Google Drive etc.) für diesen Pfad verwenden.
