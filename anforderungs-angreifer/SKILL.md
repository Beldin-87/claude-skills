---
name: anforderungs-angreifer
description: 'Angreifer für fertige Anforderungen (Spec, Tickets, User Stories): prüft Umfang und Nutzen statt Stimmigkeit, bei Neubau gegen Ziel und Messgröße, bei einer Änderung an Bestehendem mit der Beweislast bei der Änderung. Use when: der Nutzer Anforderungen angreifen, auf Sonderlocken prüfen oder wissen will, ob sich eine Änderung lohnt.'
argument-hint: "neubau | aenderung, dazu Pfad oder Ticket der Anforderungen"
---

# Anforderungs-Angreifer

Ein **Angreifer** mit frischem Kontext prüft fertige Anforderungen darauf, ob der Nutzer sie für sein Ziel braucht.
Du führst den Lauf und vertrittst den **Autor**: Der Angreifer schlägt vor, der Autor darf widersprechen, der Nutzer entscheidet.
Ergebnis ist eine Urteils-Tabelle mit Entscheidungsprotokoll; die Anforderungen selbst bleiben unverändert.

Abgrenzung: `grilling` klärt, was der Nutzer will.
Der Angreifer klärt, ob er das für sein Ziel braucht.
Der `verifier` prüft Stimmigkeit, Zahlen, Quellentreue und Umsetzung; was dem Angriff daran auffällt, reicht er unbewertet weiter.

## Modus

| Modus | Lage | Maßstab | Regeln des Angreifers |
|---|---|---|---|
| **Neubau** | Das System entsteht neu, auch als Ablösung eines Altsystems, und die Anforderungen beschreiben es als Ganzes. | Kernaufgabe, Ziel und Messgröße | [`NEUBAU.md`](NEUBAU.md) |
| **Änderung** | Das System läuft, und die Anforderung ändert oder erweitert es. | Beweislast bei der Änderung, Standard „nicht ändern“ | [`AENDERUNG.md`](AENDERUNG.md) |

Maßgeblich ist, ob es das System, in dem die Anforderung wirkt, schon gibt.
Was in beiden Modi für den Angreifer gilt (Haltung, Pflicht, Tabelle, Einwand, Fragen, Runde 2), steht in [`ANGREIFER.md`](ANGREIFER.md).
Du liest `ANGREIFER.md` und die Datei des Modus, bevor du den Angriff startest, weil du in Schritt 3 auf die Urteile antwortest.
Ein gemischter Satz wird geteilt und läuft je Teil in seinem Modus.

Verlangt der Nutzer, dass auch Neon, Gemini oder Antigravity angreift, liest du [`NEON.md`](NEON.md), bevor du den Angriff startest.

## Ablauf

### 1. Eingaben festhalten

Du legst den Arbeitsordner `anforderungs-angriff-<JJJJ-MM-TT>/` neben den Anforderungen an und schreibst die Eingaben in den Kopf von `protokoll.md`.
Liegt der Gegenstand im Tracker oder verbieten Projektregeln das Schreiben dort, liegt der Ordner im Projekt-Root.

- **Gegenstand:** Dateien oder Tickets mit Stand (Commit oder Datum) und der Zahl der Anforderungen. Jede Anforderung braucht eine ID; fehlen IDs, vergibst du A1, A2, … in Lesereihenfolge und hältst die Zuordnung im Protokoll fest.
- **Modus:** aus dem Argument, sonst nach der Tabelle oben.
- **Kernaufgabe (Neubau):** ein Satz, was das System für wen vom Auslöser bis zum Ergebnis leistet, wörtlich aus dem Zweck-Abschnitt des Gegenstands oder seiner Quelle, mit Fundstelle.
- **Ziel und Messgröße (Neubau):** was besser werden soll und woran man es abliest, etwa „manuellen Aufwand stark reduzieren“, gemessen an manuellen Schritten und Bearbeitungszeit je Vorgang. Das Ziel kommt vom Nutzer. Eine fehlende Messgröße leitest du aus dem Ziel ab und kennzeichnest sie als Annahme. Dient ein Teil der Anforderungen einem zweiten Zweck wie Abrechnung oder Nachweis, steht er als weiteres Ziel mit eigener Messgröße daneben, damit die Streichprobe ihn sieht; ein Ziel, das du selbst vorschlägst, ist eine Annahme.
- **Bestand (Änderung):** Repo, Module und Doku, auf die sich die Änderung bezieht, dazu die Belege, die ihr beiliegen (Ticket, Zahl, Vorfall).
- **Pflicht:** aus dem Pflichtenregister des Projekts (`PFLICHTEN.md`) und den Verweisen `Pflicht: …` an den Anforderungen; Form und Regeln stehen in [`PFLICHTENREGISTER.md`](PFLICHTENREGISTER.md). Der Kopf nennt je Pflicht Art, was verlangt ist, Quelle, die Anforderungen mit dem Teil, den sie trägt, und die ID, wo das Register eine vergibt; an dem, was verlangt ist, prüft der Angreifer den kleineren Schnitt. Ein Eintrag, dessen Spalte `Bestätigt von` auf `offen` steht, gilt im Angriff und ist eine Annahme. Was unmarkiert bleibt, ist angreifbar.

Gibt es weder Register noch Verweise, wird vor dem Angriff nach den Regeln des Registers markiert, im Kopf in derselben Form.
Hast du die Anforderungen geschrieben oder liegen ihre Quellen vor, markierst du selbst und kennzeichnest die Liste als Annahme; sonst fragst du den Nutzer.

Im Modus Neubau machst du mit dem Register die Gegenprobe, wenn der Gegenstand das ganze System beschreibt: Jede Pflicht hat mindestens eine Anforderung mit Verweis.
Eine Pflicht ohne Erfüller schreibst du nach `urteile-register.md`, als Zeile im Format der Tabelle aus `ANGREIFER.md`: Anforderung `– Pflicht <ID>: <Kurztitel>`, Urteil `fehlt`, Vorschlag `ergänzen: <Pflicht>`.
Im Kopf trägt sie den Vermerk `ohne Anforderung`, damit der Angreifer sie als gemeldet erkennt.
Beschreibt der Gegenstand nur einen Teil des Systems (ein Epic, ein Feature), entfällt die Gegenprobe.

Annahmen bestätigt der Nutzer in Schritt 5.
Was nur der Nutzer weiß (das Ziel, die Kernaufgabe ohne Zweck-Abschnitt, ein nicht eindeutiger Modus, Pflicht ohne Quellen), fragst du in einer Nachricht ab und beendest den Turn.
Fertig ist der Schritt, wenn der Kopf des Protokolls jede Eingabe des Modus nennt, im Modus Neubau auch das Ergebnis der Gegenprobe (Zahl der Zeilen in `urteile-register.md`, `ohne Lücke` oder `entfällt`).

### 2. Angriff (Runde 1)

Der Angreifer läuft als `executor` mit `model: opus` und frischem Kontext: Sein Auftrag ist ein Urteil, und der `verifier` brächte seine Stimmigkeits-Prüfpunkte mit.
Bis etwa 30 Anforderungen genügt ein Angreifer.
Darüber schneidest du Pakete entlang der Gliederung des Gegenstands (Epic, Kapitel) und startest je Paket einen Angreifer, alle in einer Antwort.

Das Briefing:

- **Auftrag:** `ANGREIFER.md` und die Datei des Modus (beide mit vollem Pfad) vollständig lesen, danach die Anforderungen des Pakets (Dateien, ID-Bereich, Zahl) angreifen und die Urteils-Tabelle nach `urteile-<paket>.md` im Arbeitsordner schreiben.
- **Wozu:** Der Nutzer entscheidet anhand der Tabelle, was er baut, streicht oder verschiebt.
- **Constraints:** der Kopf von `protokoll.md` mit den Eingaben aus Schritt 1; bei mehreren Paketen die Titelliste aller Anforderungen, damit der Angreifer Überschneidungen und Lücken über Paketgrenzen sieht; das Glossar des Projekts zum Nachschlagen. Das Briefing nennt, was der Angreifer liest, und die eine Datei, die er schreibt. Im Modus Änderung liest er den Bestand frei und bekommt die Belege, die der Änderung beiliegen. Wie die Anforderungen entstanden sind (Quellen, Vorgeschichte) und deine Einschätzung bleiben bei dir: Sie sind dein Material für Schritt 3.
- **Akzeptanzkriterien:** der Abschnitt „Fertig“ aus `ANGREIFER.md`, ergänzt um die Zahl der Anforderungen des Pakets.

Fertig ist der Schritt, wenn jede ID des Gegenstands in einer Tabelle steht; du zählst mit einem Befehl nach (IDs im Gegenstand gegen IDs in den Tabellen).

### 3. Autor-Antwort

Du antwortest als Autor auf jeden **Einwand** (jede Zeile, deren Vorschlag vom Behalten abweicht, siehe `ANGREIFER.md`):

- `einverstanden`, oder
- `Widerspruch: <Grund>` mit einem Beleg, den der Angreifer nicht hatte: eine Quellenstelle, eine Abhängigkeit (was ohne die Anforderung bricht), eine Pflicht, eine Zahl.

Dass etwas gewünscht oder beschlossen ist, trägt keinen Widerspruch, denn genau das prüft der Angriff.
Trifft dein Widerspruch nur einen Teil des Vorschlags, nennst du diesen Teil.
Belegst du eine Pflicht, die auf der Liste fehlt, trägst du sie im Kopf als Annahme nach.
Geht ein Einwand gegen eine Entscheidung, deren Quelle den Nutzer als Entscheider nennt, notierst du zusätzlich `Nutzerentscheidung: <Fundstelle>`, damit er sie wiedererkennt.
Fragen des Angreifers beantwortest du aus den Quellen, mit Fundstelle (`beantwortet: …`); was die Quellen offen lassen, geht in Schritt 5 an den Nutzer (`offen, an den Nutzer`).
Bei `fehlt` und `zusammenlegen` liest du die genannte oder zuständige Stelle nach, denn der Angreifer kannte fremde Pakete nur aus der Titelliste.
Die Zeilen deiner Gegenprobe aus Schritt 1 tragen den Autor-Eintrag `Gegenprobe`; bei mehreren Paketen stehen sie in `autor-register.md`.

Bei mehreren Paketen gibst du die Autor-Antwort je Paket an einen `executor` mit `model: opus`, weil das Lesevolumen in den Quellen groß ist.
Sein Briefing nennt diesen Abschnitt, `urteile-<paket>.md`, die Anforderungen und die Quellen; er schreibt `autor-<paket>.md` als `| Anforderung | Autor |` mit einer Zeile je Einwand und einem Eintrag je Frage, die Spalte Anforderung wortgleich aus der Urteils-Datei, weil sie beim Zusammenführen der Schlüssel ist.

Hast du die Anforderungen nicht geschrieben und liegen keine Quellen vor, hast du nichts zu belegen: Dann entfallen Schritt 3 und 4 samt den Spalten `Stand` und `Autor`, und der Nutzer antwortet in Schritt 5 als Autor und Entscheider zugleich.

Fertig ist der Schritt, wenn jeder Einwand und jede Frage einen Eintrag hat.

### 4. Runde 2

Den Austausch gibt es nur bei Widerspruch; den Stand unten vergibst du in jedem Fall.
Du schickst dem Angreifer per SendMessage die widersprochenen Zeilen mit deinen Gründen; ist er nicht mehr erreichbar, bekommt ein frischer Angreifer das Briefing aus Schritt 2, die Tabelle und deine Widersprüche, mit dem Auftrag, nur Runde 2 zu beantworten.
Er antwortet je Zeile `hält`, `hält, Vorschlag neu` oder `zieht zurück` (Regeln in `ANGREIFER.md`).
Damit endet der Austausch: Wo Dissens bleibt, stehen beide Positionen in der Zeile, und der Nutzer entscheidet.

Jede Zeile, die in Runde 1 ein Einwand war, trägt danach einen **Stand**:

- `einig`: Der Autor ist einverstanden; die Zeilen deiner Gegenprobe aus Schritt 1 zählen dazu.
- `strittig`: Der Autor hat widersprochen, und der Angreifer antwortet `hält`.
- `angepasst`: Der Angreifer hat Urteil oder Vorschlag geändert (`hält, Vorschlag neu` oder `zieht zurück`), und die Zeile ist weiter ein Einwand; der Autor hat die neue Fassung nicht mehr beantwortet.
- `zurückgezogen`: Die Zeile ist nach der Antwort des Angreifers kein Einwand mehr.

Erkennt der Angreifer eine Pflicht an, die auf der Liste fehlte, trägst du sie im Kopf als Annahme nach.

Fertig ist der Schritt, wenn jeder Widerspruch eine Antwort und jeder Einwand aus Runde 1 einen Stand hat.

### 5. Vorlage an den Nutzer

Bei mehreren Paketen führst du Urteile, Autor-Antworten und Runde 2 mit einem Skript zusammen, die Spalte Anforderung als Schlüssel, und lässt es nachzählen: Jeder Einwand hat einen Autor-Eintrag, jeder Widerspruch eine Antwort aus Runde 2.
Die Fragen der Angreifer heißen dabei `<Paket>-F<n>`, auch im Zusatz `(offen: …)` der Zeilen, damit jeder Verweis nach der Bündelung noch trifft.

Du schreibst ins Protokoll:

1. Die Zählung je Urteil und je Stand.
2. Die **Urteils-Tabelle** `Anforderung | Urteil | Begründung | Vorschlag | Stand | Autor` mit allen Einwänden, gruppiert nach Urteil, die Urteile gegen die Anforderung zuerst. Einwände, die nur `zusammenlegen` vorschlagen, folgen als Kurzliste `Anforderung | Vorschlag | Stand`, zurückgezogene Zeilen als Liste mit Widerspruch und Antwort. Die Zeilen ohne Einwand stehen in den `urteile-*.md`.
3. Die **Annahmen** aus dem Kopf zur Bestätigung (abgeleitete Messgröße, von dir vorgeschlagenes Ziel, von dir gesetzte oder in Runde 2 anerkannte Pflicht, Register-Eintrag mit `offen`), je mit dem, was eine andere Antwort ändert.
4. Die **Fragen**, die Fachwissen brauchen, gebündelt und nummeriert (F1, F2, …): je Frage die Zeilen, die an ihr hängen, und was jede Antwort ändert. Fragen mehrerer Pakete zum selben Sachverhalt werden eine Frage, die ihre `<Paket>-F<n>` nennt, und die Reihenfolge folgt der Zahl der abhängigen Zeilen. Eine Frage steht nur dort, wenn ihre Antwort ein Urteil oder einen Vorschlag ändert. Was der Autor aus den Quellen beantwortet hat, steht mit Fundstelle getrennt darunter.
5. Was Angreifer und Autor nebenbei an Unstimmigem gemeldet haben, unbewertet als Liste für den `verifier`.

Im Chat postest du die **Kurzform**: die Zählung mit dem Pfad des Protokolls, alle Einwände als `Anforderung | Urteil | Vorschlag | Stand` in den Gruppen der Urteils-Tabelle, die Annahmen wie im Protokoll und die Fragen mit Wortlaut und ihren Zeilen.
Begründung, Autor-Antwort, die zurückgezogenen Zeilen, die Folgen jeder Antwort und die Liste für den `verifier` stehen im Protokoll.

Die Tabelle ist ein Vorschlag, keine Kürzung.
Formuliere die Vorlage so, dass der Nutzer mit „Vorschläge annehmen, außer …“ antworten kann.
Fertig ist der Schritt, wenn das Protokoll seine fünf Teile hat, die Zahl der vorgelegten Einwände der Zählung entspricht und die Vorlage gepostet ist.
Die gepostete Vorlage beendet den Turn: Jeder Einwand wartet auf das Urteil des Nutzers.

### 6. Entscheidungsprotokoll

Nach der Antwort des Nutzers trägst du je Einwand sein Urteil in die Spalte `Nutzer-Urteil` ein:

- `angenommen`: Der Vorschlag der Zeile gilt, bei `angepasst` und `strittig` in der Fassung des Angreifers nach Runde 2.
- `bleibt, weil …`: Die Anforderung bleibt, wie sie ist, mit dem Grund des Nutzers in seinem Wortlaut; nennt er keinen, steht `bleibt`.
- `später` oder `geändert: …`: seine eigene Fassung, in seinem Wortlaut.

Eine pauschale Annahme gilt für jede Zeile, die sie abdeckt; Zeilen ohne Urteil bleiben `offen`.
Antworten auf Annahmen und Fragen lösen die abhängigen Zeilen so auf, wie die Vorlage es angekündigt hat.

Fertig ist der Lauf, wenn jeder Einwand ein Nutzer-Urteil oder `offen` trägt und dein Abschluss die Zählung nennt.
Anforderungen und Pflichtenregister ändert danach, wen der Nutzer damit beauftragt.

## Protokoll

`protokoll.md` im Arbeitsordner hat fünf Teile:

1. **Kopf:** die Eingaben aus Schritt 1, Annahmen als solche gekennzeichnet.
2. **Urteils-Tabelle:** die Listen aus Schritt 5, jede Einwand-Zeile mit der Spalte `Nutzer-Urteil`; die Spalte `Autor` trägt auch die Antwort des Angreifers aus Runde 2.
3. **Annahmen und Fragen:** je mit der Antwort des Nutzers.
4. **Urteile gesamt:** Zählung je Urteil und Verweis auf die `urteile-*.md` mit allen Zeilen.
5. **Hinweise für den Verifier:** die Liste aus Schritt 5.
