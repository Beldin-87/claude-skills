---
name: second-brain
description: 'Pflege von Sebastians Obsidian Second Brain (Vault „Bastis Schatz“). Use when: Session-Erkenntnisse ins Vault einpflegen („ins Second Brain“, „ins Vault“, via /handoff), oder Vorwissen aus dem Vault abrufen. Kapselt Ingest und Query-first über den Katalog.'
argument-hint: "ingest | query <Frage> (ohne Argument: fragen, was gebraucht wird)"
---

# Second Brain — Ingest & Query

Sebastians Claude-verwaltetes Obsidian-Vault: `C:\GitHub\Projekte\Bastis Obsidian Vault\Bastis Schatz`.
Die **Betriebsregeln stehen in der Vault-eigenen `CLAUDE.md`** (Karpathy-Prinzip) — zuerst lesen, sie sind die Autorität. Dieser Skill beschreibt nur die Operationen darüber hinaus.

## Grundwissen (gilt für Ingest und Query)

- Struktur: `raw/` immutable Quellen (nur lesen) · `wiki/` kuratierte Seiten · `index.md` Katalog (per grep nach dem Projektpräfix befragen, nie ganz laden) · `log.md` append-only (Format per `tail -3`, Eintrag anhängen, nie ganz laden) · Vault ist ein lokales Git-Repo ohne Remote (jede Schreiboperation committen, nie pushen).
- Konventionen: raw-Dateien enden auf `.source.md` (eindeutige Wikilink-Basenamen); pro Projekt Unterordner `raw/<projekt>/`, wiki-Prefix `<projekt>-`, Tag `#projekt/<name>`; Wiki-Seiten haben YAML-Frontmatter (title, tags, sources, created, updated), `[[links]]` und Fußnoten-Zitate auf die raw-Quelle.
- **Sensibles bleibt draußen:** nie Rohdaten mit Geschäfts-/Preisinformationen (z. B. `price_list.json`-Inhalte) ins Vault — nur die *Erkenntnisse darüber*. Im Zweifel fragen.

## Operation 1 — Ingest (läuft im Handoff-Ritual)

`/handoff` stößt diese Mechanik am Sessionende an — als Hintergrund-`executor`, parallel zum Übergabedokument, mit den Zielpfaden aus dem Briefing —, sobald dauerhafte Erkenntnisse entstanden sind; das ist der **Hauptschreibpfad ins Vault**. Ein direkter Nutzer-Auftrag („pflege das ins Second Brain ein“) durchläuft dieselben Schritte 1–5, dann aber in der laufenden Session und mit selbst gewählten Zielpfaden. Sessions ohne `/handoff` fängt die geplante Aufgabe `transkript-scanner` auf: Ihre Executors durchlaufen dieselben Schritte nach dem Briefing `C:\GitHub\Projekte\Claude_global_setup\transkript-scanner\executor-briefing.md`.

1. Zielpfade: Unabhängig vom Auslöser (Handoff oder Direktauftrag) wird `index.md` nur per grep nach dem Projektpräfix befragt (Beispiel: `grep -i '^- \[\[wlh-' index.md`), um den Zielabschnitt zu finden. Nennt das Briefing raw- und Wiki-Pfad, gelten sie wörtlich. Ohne vorgegebene Pfade: bei passender Seite aktualisieren statt neu anlegen (`updated:` setzen).
2. Quellmaterial als Snapshot nach `raw/<projekt>/<thema>.source.md` (immutable; bestehende raw-Dateien nie ändern).
3. Destillierte Wiki-Seite(n) in `wiki/` bauen — lieber mehrere kleine als eine große; Frontmatter, `[[links]]` (mind. zum Projekt-Hub), Fußnoten auf die raw-Quelle.
4. `index.md`: Ankerzeile des Projektabschnitts per `grep -n` finden, nur diesen Bereich mit offset/limit lesen, Katalogeintrag per Edit-Tool anfügen. `log.md`: nie ganz laden — Eintragsformat aus `tail -3 log.md` übernehmen, neuen Eintrag anhängen (Append, z. B. `>>` oder Edit am Dateiende).
5. Commit: `git -C "C:/GitHub/Projekte/Bastis Obsidian Vault/Bastis Schatz" add -A && git -C "C:/GitHub/Projekte/Bastis Obsidian Vault/Bastis Schatz" commit -m "Ingest <projekt>: <thema>"`. Kein Push, kein Remote. Schlägt der Commit fehl (etwa `index.lock` durch einen parallelen Ingest), einmal wiederholen; danach den Fehler im Bericht melden. Die geschriebenen Dateien bleiben gültig und werden mit dem nächsten Commit erfasst.

## Operation 2 — Query first (Session-Start / Vorwissen)

Wenn eine Session altes Projektwissen braucht: **nicht** Dateien in den Kontext laden, sondern gezielt über den Katalog gehen:

1. `index.md` Katalog: per grep nach dem Projektpräfix befragen, nie ganz laden (Beispiel: `grep -i '^- \[\[wlh-' index.md` für das Projekt `wlh`).
2. Die eine passende Wiki-Seite aus dem Katalog-Eintrag öffnen.
3. Aus dieser Seite antworten, mit Pfadangabe zitieren.

Nie das ganze Vault laden, nie `raw/` durchsuchen.

## Ausgemustert: Abgleich (22.08.2026)

Der frühere Abgleich Memory ↔ Vault ist ausgemustert: Auto-Memory ist seit 12.08.2026 global aus, Projekt-Sessions erzeugen keine Memory-Notizen mehr. Der letzte Abgleich lief am 22.08.2026 (log.md-Eintrag im Vault). Die fünf alten Projekt-Memory-Ordner unter `~/.claude/projects/<projekt>/memory/` bleiben als inertes Archiv liegen, ohne weitere Rolle in diesem Skill.

## Wartung

Der Wochen-Task `second-brain-wartung` ist seit 14.09.2026 deaktiviert (Vault-Graph abgeschaltet, Protokoll `entscheidung-graphify-2026-09-14.md` im Repo Claude_global_setup). Pflege des Vaults geschieht ausschließlich über Operation 1 beim Handoff.
