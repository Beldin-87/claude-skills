# Claude Code – Globale Skills

Dieses Repo liegt auf jedem Rechner unter `~\.claude\skills\` und enthält
persönliche Skills, die in **allen** Projekten verfügbar sind.
Projektspezifische Skills gehören nicht hierher, sondern in
`<Projekt>\.claude\skills\` des jeweiligen Projekts.

## Struktur

Skills werden von Claude Code rekursiv gefunden – die Ordnertiefe spielt keine
Rolle, nur `SKILL.md` zählt. Die von Matt Pocock übernommenen Skills liegen in
seinen Kategorie-Ordnern; eigene Skills liegen flach daneben.

```
skills\
├── README.md                 ← diese Datei
├── LICENSE-mattpocock        ← MIT-Lizenz der übernommenen Skills
├── engineering\              ← Matt Pocock: Entwicklungs-Skills
│   └── <skill-name>\SKILL.md
├── productivity\             ← Matt Pocock: Produktivitäts-Skills
│   └── <skill-name>\SKILL.md
├── misc\                     ← Matt Pocock: sonstige Skills
│   └── <skill-name>\SKILL.md
└── <eigener-skill>\          ← eigene Skills flach im Root (z. B. graphify)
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
- **Aktualisiert:** 2026-07-08, Commit `d574778` (Release 1.1.0). Dabei auf Matts
  neue Kategorie-Struktur umgestellt.

Übernommen wurden die Kategorien `engineering`, `productivity` und `misc`
**komplett**. Ausgelassen: `deprecated`, `in-progress` (experimentell) und
`personal` (Matts eigener Workflow).

Einzige Änderung an den Inhalten: `code-review` wurde zu `matt-code-review`
umbenannt (Ordner + `name:` im Frontmatter), um nicht mit dem eingebauten
`/code-review` von Claude Code zu kollidieren.

### Neu in dieser Aktualisierung

- Umbenennungen: `to-issues` → `to-tickets`, `to-prd` → `to-spec`
  (Matt hat die Planungs-Skills vereinheitlicht).
- Neue Skills: `wayfinder` (engineering), `migrate-to-shoehorn` und
  `scaffold-exercises` (misc).
- `ask-matt`-Router und viele Einzel-Skills (u. a. `grilling`, `code-review`,
  `prototype`, `writing-great-skills`) inhaltlich überarbeitet.

## Synchronisieren

Ganz normales Git: nach Änderungen committen und pushen, auf anderen Rechnern
`git pull`. Keine Cloud-Sync-Ordner (Google Drive etc.) für diesen Pfad verwenden.
