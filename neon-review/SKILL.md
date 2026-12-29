---
name: neon-review
description: 'Zweites, unabhängiges Code-Review durch Googles Gemini Neon über die Antigravity-CLI, zusätzlich zum Claude-Verifier. Use when: neuer Code, der Verhalten ändert, vor „fertig“ oder Commit geprüft wird; der Nutzer ein Review mit Neon, Gemini oder Antigravity verlangt.'
---

# neon-review

Neon prüft dieselbe Änderung wie der Claude-Verifier, mit dem **unabhängigen Blick** eines anderen Modells.
Es ergänzt den Verifier und ersetzt ihn nicht.
Unabhängig heißt: Neon erfährt weder deine Vermutungen noch die Funde des Verifiers, und umgekehrt.

Soll Neon statt Code fertige Anforderungen angreifen, führt der Skill `anforderungs-angreifer` den Lauf; dort beschreibt `NEON.md` den Aufruf.

## 1. Briefing schreiben

Schreib Auftrag und Akzeptanzkriterien in eine Datei im Scratchpad; es ist derselbe Text, den der Verifier als Auftrag und Kriterien bekommt.
Diff, Dateiliste, Prüfvorgehen, Berichtsformat und die Regeldateien des Projekts (`CLAUDE.md`, `AGENTS.md`, `.claude/rules/` und Ähnliches) ergänzt das Skript.
Neon kann nur Dateien lesen: Ergebnisse von Tests oder Befehlen, die für das Urteil zählen, schreibst du ins Briefing.

## 2. Beide Prüfer gleichzeitig starten

Starte Neon mit `run_in_background` und in derselben Nachricht den `verifier`:

```bash
python ~/.claude/skills/neon-review/neon_review.py --repo <Repo> --briefing <Datei>
```

- Uncommittete Änderungen sind der Normalfall. Ist ein Teil schon auf dem Branch committet, kommt `--base <Hauptbranch>` dazu, etwa `--base main`.
- Liegen fremde Änderungen im Ordner, nennst du am Ende deine eigenen Pfade ab Repo-Wurzel; bei einer Umbenennung den alten und den neuen.
- `--effort xhigh` ist für kritischen Code, der Default ist `high`.

Bis beide fertig sind, bleibt der geprüfte Stand unverändert; sonst passen die Zeilenangaben nicht mehr.

## 3. Funde beurteilen

Lies für jeden Fund die Stelle im Code nach, bevor du ihn annimmst oder verwirfst; Neon meldet auch Unsicheres.
Bestätigte Funde behebst du wie die des Verifiers.
Fertig ist der Schritt, wenn jeder Fund von Neon entweder behoben ist oder du sagen kannst, warum er nicht zutrifft.

Dem Nutzer berichtest du in ein bis drei Sätzen: was nur Neon gefunden hat, was du davon behoben und was du mit welchem Grund verworfen hast.

## Wenn Neon ausfällt

Das Skript endet dann mit Exit 1 und `Kein Neon-Bericht: <Grund>`, etwa bei Kontingent, Login oder Zeitlimit.
Einen Versuch wiederholst du, wenn der Grund vorübergehend aussieht.
Danach genügt der Claude-Verifier für den Commit, und du meldest dem Nutzer, dass Neon fehlt und warum.
Bei `authentication required` meldet sich der Nutzer selbst mit `agy login` in seinem Terminal an.

## Was an Google geht

Neon kann jede Datei der Kopie lesen: alles, was Git verfolgt oder als neue Datei sieht.
Draußen bleiben Dateien, deren Name auf der Liste `GEHEIM` im Skript steht (`.env`, Schlüssel, Zugangsdaten); der Bericht nennt sie.
Geheimnisse in anderen Dateien erkennt das Skript nicht. Siehst du welche in der Änderung, startest du Neon nicht und sagst es dem Nutzer.
Inhalte von Submodulen und eingebetteten Repos fehlen in der Kopie; der Bericht nennt auch sie.
Dasselbe gilt für die Ordner `.agents`, `.agent`, `_agents` und `_agent`, weil `agy` daraus Hooks laden würde; Änderungen daran stehen nur im Diff.
Schließt die CLAUDE.md eines Projekts Neon oder fremde Dienste aus, entfällt das Neon-Review dort.
