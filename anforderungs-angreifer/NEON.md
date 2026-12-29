# Neon als zweiter Angreifer

Nur auf Zuruf des Nutzers.
Neon greift denselben Gegenstand nach denselben Regeln an wie der Claude-Angreifer, mit dem unabhängigen Blick eines anderen Modells: Keiner der beiden sieht die Urteile des anderen.
Die Schritte in `SKILL.md` gelten weiter; hier steht, was dazukommt.

Neons Tabelle ist ein **eigenes Paket** mit dem Namen `neon-<paket>`.
So bleibt die Spalte Anforderung überall wortgleich, und Neons Fragen heißen nach der Regel aus Schritt 5 `neon-<paket>-F<n>`.

## Schritt 2: beide gleichzeitig starten

Je Paket startest du Neon mit `run_in_background`, in derselben Nachricht wie den Angreifer:

```bash
python ~/.claude/skills/neon-review/neon_angriff.py --modus neubau --kopf <Arbeitsordner>/protokoll.md --umfang "A1 bis A12 (12 Anforderungen) in spec.md; glossar.md nur zum Nachschlagen" spec.md glossar.md > <Scratchpad>/urteile-neon-<paket>.md
```

- **Neubau:** Neon sieht nur die genannten Dateien und den Kopf.
- **Änderung:** `--modus aenderung --repo <Repo>`. Neon liest zusätzlich das ganze Projekt als Bestand, ohne die Ordner `anforderungs-angriff-*`. Die Belege, die der Änderung beiliegen, nennst du als Dateien mit.
- Quellen, Vorgeschichte und deine Einschätzung bleiben wie beim Angreifer draußen. Tickets aus einem Tracker speicherst du vorher als Datei.
- Die Ausgabe geht zuerst in den Scratchpad. In den Arbeitsordner kopierst du sie, wenn auch der Claude-Angreifer fertig ist, weil er dort lesen darf.
- Der Text geht an Google. Stehen Personen-, Kunden- oder Vertragsdaten darin, sagst du es dem Nutzer vor dem Start und wartest auf sein Ja.
- Bei Exit 1 läuft der Angriff ohne Neon weiter, und deine Vorlage nennt den Grund.

Fertig ist der Schritt, wenn auch in Neons Tabelle jede ID des Pakets steht; du zählst sie nach wie die anderen.

## Schritt 3 und 4: antworten

Als Autor antwortest du auf Neons Einwände wie auf die anderen.
Runde 2 gibt es mit Neon nicht: Jeder Widerspruch gegen einen Einwand aus einem Neon-Paket ist `strittig`, und das Nachzählen der Antworten aus Runde 2 lässt diese Pakete aus.

## Schritt 5: vorlegen

Die Urteils-Tabelle und die Kurzform bekommen eine Spalte `Angreifer`:

- `beide`: Urteil, Vorschlag (auch in anderen Worten) und Stand sind gleich. Die zwei Zeilen werden eine.
- `Claude` oder `Neon`: Nur einer erhebt den Einwand, oder Urteil, Vorschlag oder Stand weichen ab. Jede Zeile bleibt für sich, auch wenn der Claude-Angreifer seinen gleichen Einwand in Runde 2 zurückgezogen hat.

Die Zählung nennt zusätzlich, wie viele Einwände beide hatten und wie viele nur Neon.
