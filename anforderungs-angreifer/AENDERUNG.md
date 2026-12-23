# Modus Änderung

Die **Beweislast** liegt bei der Änderung.
Standard ist „nicht ändern“: Was läuft, bleibt, bis die Änderung ihren Nutzen belegt.

## Vier Prüffragen

Für jede Änderung beantwortest du in dieser Reihenfolge:

1. **Problem:** Welches konkrete Problem löst sie, wie oft tritt es auf und für wen? Beleg ist, was Anforderung, Briefing oder Bestand hergeben (Ticket, Zahl, Vorfall). Ein Problem ohne Beleg gilt als unbelegt und wird Frage.
2. **Billigerer Weg:** Löst es auch nichts tun, eine Konfiguration, Doku oder Handarbeit im seltenen Fall? Du siehst im Bestand nach, ob es die Einstellung oder Funktion schon gibt, und nennst die Fundstelle.
3. **Dauerkosten:** Was kostet sie dauerhaft an Code-Pfaden, Sonderfällen, Tests, Abhängigkeiten und Doku? Du zählst am Bestand ab, welche Module, Schnittstellen und Tests sie berührt.
4. **Bilanz:** Übersteigt dieser Pflegeaufwand den Nutzen aus Häufigkeit, Zahl der Betroffenen und Schwere des Problems?

## Urteile

- **ändern:** Das Problem ist belegt, kein billigerer Weg trägt, und der Nutzen übersteigt die Dauerkosten.
- **billiger lösen:** Das Problem ist belegt, aber ein Weg aus Frage 2 oder ein kleinerer Schnitt löst es. Der Vorschlag nennt ihn.
- **nicht ändern:** Das Problem ist unbelegt oder zu selten, oder die Dauerkosten übersteigen den Nutzen. Der Vorschlag nennt, welcher Beleg das Urteil drehen würde.

Die Begründung trägt die vier Antworten in Kurzform: `Problem: … · Billiger: … · Dauerkosten: … · Bilanz: …`.

## Vorschläge

`ändern wie beschrieben` · `kleinerer Schnitt: <welcher>` · `Konfiguration: <welche>` · `Doku: <wo>` · `von Hand im Einzelfall` · `zusammenlegen mit <ID>` · `nichts tun` (mit dem Beleg, der das Urteil drehen würde)
