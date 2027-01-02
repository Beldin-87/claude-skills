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
├── LICENSE-creator-distill   ← MIT-Lizenz für creator-distill und creator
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
- **Aktualisiert:** 2026-12-23, Commit `6634aff`, per Drei-Wege-Merge (Basis
  `abeeaf9`), vorher mit `skill-inspector` geprüft. Inhaltlich:
  `matt-code-review` prüft auch uncommittete Änderungen, `grilling` stellt keine Fragen mehr, solange
  Subagents noch suchen. Entfernt, weil upstream gestrichen:
  `setup-pre-commit` und `teach/GLOSSARY-FORMAT.md`. Konflikte in `grilling`,
  `implement` und `implement-spec` von Hand aufgelöst. `ea` (früher
  `chief-of-staff`) und `perfect-docs` liegen in `in-progress` und bleiben
  ausgelassen.
- **Aktualisiert:** 2027-01-02, Commit `558baad`, per Drei-Wege-Merge (Basis
  `6634aff`), ohne Konflikte. Inhaltlich: `implement` ruft `tdd` vor jeder
  Verhaltensänderung auf, `domain-modeling` qualifiziert mehrdeutige
  Allgemeinbegriffe, `improve-codebase-architecture` lädt Mermaid ohne
  `securityLevel: "loose"`.
- **Aktualisiert:** 2027-01-02, Commit `03e803c`, per Drei-Wege-Merge (Basis
  `558baad`), ohne Konflikte. Inhaltlich: `implement` beansprucht ein
  abgerufenes Ticket im Tracker, `setup-matt-pocock-skills` schreibt den Block
  „Agent skills" als kurze Verweise. Entfernt, weil upstream gestrichen:
  `codebase-design/DESIGN-IT-TWICE.md`.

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
  erhalten! Matts Zeile zu Datum und Uhrzeit („Start the document with …")
  verweist hier auf die Stelle direkt unter dem Doc-Header, weil die erste
  Zeile lokal der Session-Name ist.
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
  am 2026-09-23 entfernt. Selbst auslösen kann Claude davon nur `handoff`:
  `to-spec` und `to-tickets` stehen in `~/.claude/settings.json` unter
  `skillOverrides` auf `user-invocable-only`, weil sie in den Issue-Tracker
  schreiben; Claude schlägt sie vor, der Nutzer startet sie. Bei künftigen
  Updates erhalten!
- `implement/SKILL.md`: Seit 2026-12-23 läuft `matt-code-review` vor dem Commit
  (upstream: erst committen, dann Review), weil die globale CLAUDE.md die
  Prüfung vor dem Commit verlangt. Bei künftigen Updates erhalten!
- `to-spec/SKILL.md` und `to-tickets/SKILL.md` tragen seit 2026-12-05 Zusätze
  zum Pflichtenregister (`PFLICHTEN.md` im Projekt, Verweis `Pflicht: P-<nn>`).
  Es sind reine Einfügungen neben Matts Text:
  - `to-spec`: Absatz „Obligations" zwischen Schritt 3 und `<spec-template>`.
  - `to-tickets`, Schritt 1: Schlusssatz „If the project has an obligation
    register (`PFLICHTEN.md`), read it too."
  - `to-tickets`, Schritt 3: Absatz „Carry obligations" nach dem Absatz über
    die Blocking Edges.
  - `to-tickets`, Schritt 4: Absatz „Where `PFLICHTEN.md` applies" zwischen
    der Liste je Ticket und „Ask the user".
  - `to-tickets`, beide Ticket-Vorlagen: Zeile `**Pflicht:**` vor
    `**Status:**`, Abschnitt `## Pflicht` nach `## Blocked by`.

  Form und Regeln des Registers stehen im eigenen Skill
  `anforderungs-angreifer` (`PFLICHTENREGISTER.md`), auf den die Zusätze
  verweisen. Bei jedem Update gilt: Matts neue Fassung übernehmen und die
  gelisteten Zusätze wieder einpflegen. Ändert Matt eine Stelle, an der ein
  Zusatz sitzt, gilt sein Text, und der Zusatz wird an der genannten Stelle
  neu eingesetzt. Kontrolle nach dem Update:
  `grep -c PFLICHTEN to-spec/SKILL.md to-tickets/SKILL.md` ergibt 1 und 5.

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

### `creator-distill` und `creator` (seit 2026-12-16)

Beide Skills stammen aus
[n4wmachine/creator-distill](https://github.com/n4wmachine/creator-distill)
(MIT-Lizenz, siehe `LICENSE-creator-distill`). Übernommen sind
`skills/creator-distill` und `skills/creator` unverändert vom Commit `88b0a1c`.

- **Sicherheitsprüfung:** 2026-12-16 mit `skill-inspector`, Urteil CAUTION.
  SkillSpector meldet für `creator-distill` 47/100, Gesamtstufe MEDIUM: ein HIGH
  `AE1` (Verweis auf den eigenen Installationspfad, den der Scanner nicht
  auflösen konnte), ein MEDIUM `LP3` (keine deklarierten Berechtigungen) und
  drei MEDIUM `AST4` (`subprocess` ohne Shell). `creator` hat 0/100 ohne Funde.
  Beide Berichte gelten als „partial“, weil der Scanner Pfadverweise in den
  `SKILL.md` nicht auflösen konnte. Ein Verifier mit frischem Kontext hat den
  Stand vor dem Commit gegengelesen. Der erste Commit des Repos stammt vom
  2026-12-15, dem Tag vor der Prüfung.
- **Leitplanken:**
  - `--mode transcript` verwenden und `/watch` (`bradautomates/claude-video`)
    nicht installieren, solange es nicht eigens geprüft ist. Der Modus allein
    schließt `/watch` nicht aus: Der Ablauf ruft es auch für Videos ohne
    Untertitel auf, und `--reextract` steht standardmäßig auf `visual`. Ohne
    installiertes `/watch` scheitert nur dieser Schritt.
  - Nur Kanäle destillieren, denen man vertraut. Untertitel und Titel gehen
    ohne Inhaltsfilter an die Extraktions-Subagents, also schon während des
    Laufs, und über sie in den Creator-Ordner. Im Transcript-Modus brauchen die
    Subagents nur Lesen und Schreiben in diesem Ordner.
  - Vor dem ersten `/creator <slug>` alle Dateien des Creator-Ordners auf
    anweisungsartige Sätze durchsehen: `BRAIN.md`, `heuristics.md`,
    `voice-and-lens.md`, `changelog.md` und `playbooks/`. `/creator` lädt sie in
    den laufenden Chat.
- **Bekannte Schwächen im Code** (unverändert übernommen):
  - `scripts/cleanup.py` löscht `<creator-dir>/.cache`, ohne zu prüfen, dass der
    übergebene Ordner unter `~/.agents/creators` liegt.
  - `scripts/catalog.py` übergibt die URL ohne `--` an `yt-dlp`. Ein Wert der
    Form `--url=-…` oder eine manipulierte `channel_url` in `sources/index.json`
    wirkt als `yt-dlp`-Option. URLs deshalb von Hand übergeben, nicht aus
    fremden Dateien übernehmen.
  - `source_id` geht ungeprüft in Dateinamen ein; bei YouTube-IDs ist das
    unkritisch.
- **Voraussetzung:** `yt-dlp` auf dem PATH, dazu Python ab 3.10.
- **Pfade:** Die `SKILL.md` nennt `~/.agents/skills/creator-distill` als
  Standard für `SKILL_DIR`; hier gilt der Ordner unter `~/.claude/skills/`.
  `/watch` sucht sie unter `~/.agents/skills/watch`. Die Ergebnisse liegen unter
  `~/.agents/creators/<slug>/`, sofern die Umgebungsvariable `CREATORS_ROOT`
  nichts anderes vorgibt.
- **Updates:** den Diff gegen `88b0a1c` lesen, bevor eine neue Fassung
  übernommen wird.

### `humanizer` (seit 2026-07-13)

Stammt aus [blader/humanizer](https://github.com/blader/humanizer) (MIT-Lizenz).
Übernommen ist nur die `SKILL.md`.

- **Humanizer-Stand:** Commit `4440bf2` (Version 5.0.2), übernommen am
  2027-01-02. Diese Zeile bei jedem Update anpassen, der Scan
  `skill-update-scan` nimmt sie als Basis.
- **Lokale Abweichung:** Keine Fakten hinzufügen, die nicht aus Text, Quelle
  oder vom Nutzer stammen. Upstream erlaubt seit 4.0.0 Fakten, die das Modell
  für wahr hält. Geändert sind „How to edit" Schritt 2 und 4, das
  „After"-Beispiel in §12 und je ein Satz in §14 und §17. Bei künftigen Updates
  erhalten! Kontrolle: `grep -c "supplied source" humanizer/SKILL.md` ergibt 4.

### `skill-inspector` (seit 2026-09-23)

Stammt aus [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)
(Apache-2.0, siehe `skill-inspector/LICENSE`), dort
`skills/skill-inspector/SKILL.md`. Dasselbe Repo liefert das Prüfprogramm
`skillspector`, das getrennt per `pip` installiert ist.

- **Skill-Inspector-Stand:** Commit `c96f07c7`, am 2027-01-02 per
  Drei-Wege-Merge übernommen (Basis `64c62999`). Diese Zeile bei jedem Update
  anpassen, der Scan `skill-update-scan` nimmt sie als Basis.
- **Lokale Zusätze:** Abschnitt „Environment Notes" (Windows-Hinweise und
  „Prior-review baseline"), Verweis darauf in Schritt 2, Hinweis auf `issues`
  und `id` in Schritt 3. Bei künftigen Updates erhalten. Den Windows-Aufruf
  selbst stellt seit `c96f07c7` Upstream.

## Eigene Skills

### `splan` (seit 2026-12-12)

Eigene Fassung von Lucas Meijers „LPlan“: Abstimmung vor der Umsetzung als
nummerierte Vorschläge statt Fragen. Der Agent schreibt die Entscheidung hin,
die er treffen würde; Begründung und Alternativen sind eingeklappt, und der
Nutzer antwortet knapp (`ok`, `3B`, `3: Text`, `3?`, `umsetzen`).

- **Abgrenzung zu `grilling`:** `grilling` stellt Fragen mit Optionen, und der
  Nutzer entscheidet jede einzeln; das passt, wenn er selbst abwägen will.
  `splan` legt Entscheidungen vor, und der Nutzer widerspricht nur, wo er
  anders entscheidet; das passt, wenn er meist die Empfehlung nimmt. Einziger
  Auslöser ist der Name „splan“, damit die beiden Descriptions nicht doppelt
  feuern.
- **Herkunft:** Idee und Mechanik aus Meijers Talk „Forget AGI. You're
  Surrounded by Low-Hanging Fruit“ (AI Engineer, 2026-12-11,
  https://www.youtube.com/watch?v=-ZQHi-OiED0, ab 11:58) und seinem Skill
  `lplan` (https://github.com/lucasmeijer/AgentsInTheCloud unter
  `.agents/skills/lplan`, MIT; textgleich in `lucasmeijer/lucas-skills`, dort
  ohne Lizenz). Der Text hier ist neu geschrieben, kein Upstream-Abgleich.
- **Abweichungen von LPlan:** Jede Runde zählt wieder ab 1. Die Leseregel ist
  verallgemeinert (gelesen bis zur höchsten genannten Nummer), dazu kommen
  `3: Text` und `3?`. Eingeklappt wird über das Widget-Tool der Desktop-App
  nach der Vorlage `splan/runde.html`, mit Schaltflächen, die die Kurzantwort
  ins Eingabefeld legen; ohne Widget steht nur die Liste der Aussagen da, und
  `3?` holt den Hintergrund (LPlan schreibt dafür eine HTML-Datei).
- **Aus der Probe vom 2026-12-12:** Eine Runde hat höchstens 10 Vorschläge und
  keine Mindestzahl (LPlan: 4 bis 10), und die Aussage nennt die kleinste
  Lösung; Erweiterungen stehen als Alternativen im Hintergrund. Grund: Im
  Probelauf stand eine unverlangte Prüfung samt Test als eigener Vorschlag da,
  und ein `ok` hätte sie mit angenommen.

### `neon-review` (seit 2026-12-29)

Zweites Code-Review durch Googles Gemini über die Antigravity-CLI (`agy`),
zusätzlich zum Claude-Verifier: Helium als Standard, Neon für kritischen Code
(`--modell neon --effort xhigh`). `neon_review.py` legt eine Wegwerfkopie des
Arbeitsstands ohne `.git` an, startet `agy` darin und gibt den Bericht aus.
`neon_angriff.py` lässt Neon auf Zuruf fertige Anforderungen angreifen; den
Lauf führt `anforderungs-angreifer` (dort `NEON.md`).

- **Warum Helium (Entscheidung vom 2026-12-30):** Im Vergleich an fünf erfundenen
  Änderungen fanden beide Modelle in zwei Runden alle 19 eingebauten Fehler;
  Helium kostet je Review schätzungsweise halb so viel Kontingent (über Tokens und
  API-Preis; direkt messen ließ es sich nicht, weil nebenher andere Gemini-Läufe
  liefen). Der Test war zu leicht, um bei schweren Fehlern einen Unterschied
  zu zeigen, deshalb bleibt kritischer Code bei Neon. Der Angriff auf
  Anforderungen läuft weiter mit Neon, weil der Vergleich ihn nicht abdeckt.
- **Voraussetzung je Rechner:** Python ab 3.10, `winget install Google.AntigravityCLI`,
  einmal `agy login`, dazu ein Google-Abo mit Helium und Neon (AI Pro oder Ultra).
- **Warum Kopie, eigener Agent und Rechteregeln:** Ausprobiert mit agy 1.6.5:
  Im Modus `auto` las Neon trotz `--sandbox` Dateien außerhalb des
  Arbeitsordners und legte Dateien an. Websuche und Subagents liefen auch mit
  einer Ablehnregel. Erst ein eigener Agent mit `tools: [read_file]` nimmt ihm
  diese Werkzeuge; Lesen außerhalb der Kopie beendet den Lauf ohne Ergebnis.
- **`SUCCESS` ohne Bericht:** agy meldet auch dann Erfolg, wenn ein verweigertes
  Werkzeug den Lauf beendet hat; das Skript wertet eine leere Antwort und eine
  fehlende Schlusszeile als Ausfall.
- **Tests:** im Skill-Ordner `python -m unittest test_neon_review`, ohne Netz.

## Synchronisieren

Ganz normales Git: nach Änderungen committen und pushen, auf anderen Rechnern
`git pull`. Keine Cloud-Sync-Ordner (Google Drive etc.) für diesen Pfad verwenden.
