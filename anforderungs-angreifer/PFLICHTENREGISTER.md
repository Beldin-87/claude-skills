# Pflichtenregister

Eine **Pflicht** ist, was ein Projekt bauen muss, weil es Dritten gegenüber gebunden ist.
Das Register hält jede Pflicht einmal fest, mit ihrer Quelle; Anforderungen und Tickets verweisen darauf.
Wer Anforderungen schreibt, trägt ein; wer sie zerlegt, trägt den Verweis mit; der Angreifer liest.

## Register

`PFLICHTEN.md` liegt im Projekt-Root, ein Register je Projekt; wer einträgt, legt es an, wenn es fehlt.
Einen anderen Ort nennt die `CLAUDE.md` des Projekts.

`| ID | Art | Was verlangt ist | Quelle | Bestätigt von |`

- **ID:** `P-01`, `P-02`, … fortlaufend; eine vergebene ID bleibt.
- **Art:** eine der vier aus der Tabelle unten.
- **Was verlangt ist:** das Verhalten oder Ergebnis, das die Quelle fordert, so eng, wie sie es fordert.
- **Quelle:** eine Fundstelle, die sich nachlesen lässt.
- **Bestätigt von:** der Nutzer oder Fachverantwortliche, der die Pflicht bestätigt hat, mit Datum. Hat der Nutzer die Pflicht selbst genannt, steht er dort; sonst schreibt, wer einträgt, `offen`. Ein Eintrag mit `offen` gilt als Pflicht, bis der Nutzer ihn bestätigt oder verwirft.

| Art | Was sie ist | Quelle |
|---|---|---|
| `Recht` | Gesetz, Regulatorik, Datenschutz, Aufbewahrung | Norm mit Paragraph, Bescheid, Konzept mit Abschnitt |
| `Vertrag` | Zusage an einen einzelnen Kunden oder Partner | Vertrag mit Klausel |
| `Abrechnung` | Eine erbrachte Leistung wird abrechenbar | Preisliste mit Position, Vertrag mit Preisklausel |
| `Zusage` | Was das Unternehmen allen Kunden oder öffentlich zugesichert hat, etwa „keine Doppellieferung“ | Dokument, das die Zusage nach außen ausspricht (AGB, Leistungsbeschreibung, SLA), mit Fundstelle |

## Verweis

An der Anforderung oder am Ticket steht `Pflicht: P-03 (K1–K3)`, als Zeile oder unter einer Überschrift `Pflicht`.
Die Klammer nennt den Teil, den die Pflicht trägt (Kriterien, Halbsatz); fehlt sie, trägt die Pflicht die ganze Anforderung.
Was außerhalb der Klammer liegt, ist unmarkiert.
Mehrere Pflichten stehen durch Komma getrennt: `Pflicht: P-01 (K1), P-04 (K3)`.
Eine einzelne Änderung ohne Spec in einem Projekt ohne Register trägt die Pflicht in einer Zeile selbst: `Pflicht: <Art>, <Quelle>, gilt für <Teil>`.

## Regeln

- **Quelle zuerst:** Ein Eintrag entsteht, sobald seine Quelle genannt ist. Eine vermutete Pflicht ohne Fundstelle wird Frage an den, der die Quelle nennen kann; bis dahin ist die Anforderung unmarkiert.
- **Pflicht bindet gegenüber Dritten:** Was das Projekt für sich entschieden hat („so beschlossen“, „im Altsystem so“, „der Kunde wünscht es“), ist eine Entscheidung und bleibt angreifbar. Ein Wunsch wird Pflicht, sobald ein Vertrag oder eine Zusage nach außen ihn trägt.
- **Abrechnung ist zuerst ein Ziel:** Was der Abrechnung dient, misst sich an einem Ziel wie „jede erbrachte Leistung wird vollständig und richtig abgerechnet“, das neben dem Hauptziel steht. Die Art `Abrechnung` bekommt nur, was eine freigegebene Preisquelle ausdrücklich verlangt und das Ziel allein nicht trüge, etwa eine eigene Rechnungsposition.
- **Jede Pflicht hat einen Erfüller:** Zu jedem Eintrag gibt es mindestens eine Anforderung und nach dem Zerlegen mindestens ein Ticket mit Verweis. Eine Pflicht, die in keine Anforderung passt (Aufbewahrung, Protokollierung), bekommt eine eigene.
