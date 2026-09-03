---
name: second-brain
description: "Pflege von Sebastians Obsidian Second Brain (Vault „Bastis Schatz"). Use when: Session-Erkenntnisse ins Vault einpflegen („ins Second Brain", „ins Vault", via /handoff), oder Vorwissen aus dem Vault abrufen. Kapselt Ingest und Query-first inkl. graphify-Update."
argument-hint: "ingest | query <Frage> (ohne Argument: fragen, was gebraucht wird)"
---

# Second Brain — Ingest & Query

Sebastians Claude-verwaltetes Obsidian-Vault: `C:\GitHub\Projekte\Bastis Obsidian Vault\Bastis Schatz`.
Die **Betriebsregeln stehen in der Vault-eigenen `CLAUDE.md`** (Karpathy-Prinzip) — zuerst lesen, sie sind die Autorität. Dieser Skill beschreibt nur die Operationen darüber hinaus.

## Grundwissen (gilt für Ingest und Query)

- Struktur: `raw/` immutable Quellen (nur lesen) · `wiki/` kuratierte Seiten · `index.md` Katalog (immer zuerst lesen) · `log.md` append-only.
- Konventionen: raw-Dateien enden auf `.source.md` (eindeutige Wikilink-Basenamen); pro Projekt Unterordner `raw/<projekt>/`, wiki-Prefix `<projekt>-`, Tag `#projekt/<name>`; Wiki-Seiten haben YAML-Frontmatter (title, tags, sources, created, updated), `[[links]]` und Fußnoten-Zitate auf die raw-Quelle.
- **Sensibles bleibt draußen:** nie Rohdaten mit Geschäfts-/Preisinformationen (z. B. `price_list.json`-Inhalte) ins Vault — nur die *Erkenntnisse darüber*. Im Zweifel fragen.
- graphify-**Outputs** (graph.json, GRAPH_REPORT.md, graph.html) liegen im **Elternordner** des Vaults (`C:\GitHub\Projekte\Bastis Obsidian Vault\graphify-out\`), weil dort gebaut wird (cwd = Elternordner). Der Extraktions-**Cache** dagegen liegt per Design unter `<Vault>\graphify-out\cache\` (`cache_dir(root)` verankert am Scan-Root) — das ist korrekt so, NICHT verschieben (kostet sonst alle Cache-Treffer). Obsidian indexiert ihn nicht: `graphify-out/` steht in den Excluded files (`.obsidian/app.json` → `userIgnoreFilters`); falls dieser Eintrag fehlt, ergänzen. `detect` überspringt `graphify-out` beim Scan ohnehin (`_SKIP_DIRS`).

## Operation 1 — Ingest (läuft im Handoff-Ritual)

`/handoff` führt diese Mechanik am Sessionende selbst aus, sobald dauerhafte Erkenntnisse entstanden sind — das ist der **einzige Schreibpfad ins Vault**. Auch ein direkter Nutzer-Auftrag außerhalb eines Handoffs („pflege das ins Second Brain ein") folgt derselben Mechanik.

1. `index.md` lesen — gibt es schon eine passende Seite? Dann aktualisieren statt neu anlegen (`updated:` setzen).
2. Quellmaterial als Snapshot nach `raw/<projekt>/<thema>.source.md` (immutable; bestehende raw-Dateien nie ändern).
3. Destillierte Wiki-Seite(n) in `wiki/` bauen — lieber mehrere kleine als eine große; Frontmatter, `[[links]]` (mind. zum Projekt-Hub), Fußnoten auf die raw-Quelle.
4. `index.md` (Eintrag im Projekt-Abschnitt) + `log.md` (neuer append-only Eintrag mit Datum und Operation) nachziehen.
5. Graph-Update darf entfallen (siehe unten) — dann im log.md-Eintrag „Graph-Update: übernimmt Wochen-Task" vermerken. Im Handoff-Dokument nur auf die eingepflegten Seiten verweisen, ggf. plus „Nächste Session: mit `graphify query '…'` starten".

## Operation 2 — Query first (Session-Start / Vorwissen)

Wenn eine Session altes Projektwissen braucht: **nicht** Dateien in den Kontext laden, sondern:

```
# cwd: C:\GitHub\Projekte\Bastis Obsidian Vault  (Elternordner, dort liegt graphify-out/)
graphify query "<Frage>"            # ggf. --budget 1500 zum Deckeln
```

Fallback ohne graphify-CLI: Interpreter aus `graphify-out\.graphify_python` nutzen (`& (Get-Content graphify-out\.graphify_python) -m graphify query "…"`). Antworten nur aus dem Graph-Output, `source_location` zitieren. Nur wenn der Graph die Frage nicht beantwortet: gezielt die eine passende Wiki-Seite lesen (via `index.md`), nie das ganze Vault.

## Ausgemustert: Abgleich (22.08.2026)

Der frühere Abgleich Memory ↔ Vault ist ausgemustert: Auto-Memory ist seit 12.08.2026 global aus, Projekt-Sessions erzeugen keine Memory-Notizen mehr. Der letzte Abgleich lief am 22.08.2026 (log.md-Eintrag im Vault). Die fünf alten Projekt-Memory-Ordner unter `~/.claude/projects/<projekt>/memory/` bleiben als inertes Archiv liegen, ohne weitere Rolle in diesem Skill.

## Graph-Update (nach jedem Ingest)

Aus dem **Elternordner** heraus per graphify-Skill: `/graphify "C:\GitHub\Projekte\Bastis Obsidian Vault\Bastis Schatz" --update` (inkrementell, nur neue/geänderte Dateien; Extraktions-Cache macht das billig).

Gelernte Stolpersteine (Windows):
- `.obsidian\*.json` vor dem Build aus dem detect-Korpus strippen (sonst Rausch-Knoten aus Obsidian-Config).
- Reine JSON-Merges mit nacktem Python (ohne graphify-Import) ausführen — der schwere Import (graspologic) hängt gelegentlich minutenlang; für Build/Cluster-Schritte großzügige Timeouts setzen.
- PowerShell 5.1: `Out-File -Encoding utf8` schreibt BOM, das graphify nicht parst → JSON-Dateien immer von Python schreiben lassen; für Konsolen-Ausgabe `$env:PYTHONIOENCODING = "utf-8"`.
- Ist `GEMINI_API_KEY`/`GOOGLE_API_KEY` gesetzt, macht Gemini die semantische Extraktion (spart Claude-Tokens) — einmal pro Lauf erwähnen, falls nicht gesetzt, dann ohne weitermachen.

## Wöchentlicher Wartungs-Task (So 20:00, seit 2026-07-31)

Ein geplanter Task fährt sonntags 20:00 das Graph-Update über alle seit dem letzten Lauf geänderten Vault-Dateien (inkl. der von Handoff-Ingests aufgeschobenen). Läuft eine manuelle Session, gilt weiterhin: Graph-Update direkt mitmachen schadet nie — der Wochen-Task erkennt über das Manifest, dass nichts zu tun ist.
