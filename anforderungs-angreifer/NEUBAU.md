# Modus Neubau

Maßstab sind Kernaufgabe, Ziel und Messgröße aus deinem Briefing.
Dass das Altsystem etwas kann, zählt dabei nicht als Nutzen.
Nennt das Briefing mehrere Ziele, führst du jede Prüfung gegen jedes Ziel: Es gilt das günstigste Urteil (`Kern` vor `stützt den Kern` vor den übrigen); fällt jedes Urteil gegen die Anforderung aus, gilt das zum erstgenannten Ziel.
Ist eine Anforderung `Kern`, weil ein Ziel an ihr hängt und nicht die Kernaufgabe, trägt das Urteil dieses Ziel als Zusatz, etwa `Kern (Ziel 2)`; so lässt sich zählen, was an einem angenommenen Ziel hängt.

## Urteile

Jede Anforderung bekommt genau eines, per **Streichprobe**: Denk sie weg und sieh, was mit Kernaufgabe und Messgröße geschieht.
Die Begründung nennt in wenigen Sätzen, was die Streichprobe ergibt.

- **Kern:** Ohne sie erfüllt das System die Kernaufgabe nicht, oder das Ziel wird verfehlt, weil die Messgröße stehen bleibt.
- **stützt den Kern:** Selbst keine Kernaufgabe, aber eine Kern-Anforderung arbeitet ohne sie nicht oder nicht verlässlich. Die Begründung nennt die gestützte Anforderung mit ID; findest du keine, gilt eines der anderen Urteile.
- **Sonderlocke:** Bedient einen Einzelfall, einen Einzelkunden, eine Gewohnheit oder Komfort. Die Streichprobe kostet weder Kernaufgabe noch Messgröße, und der seltene Fall ließe sich von Hand erledigen.
- **Scheinänderung:** Wirkt wie Fortschritt, bewegt die Messgröße aber nicht. Typisch: Sie bildet den bisherigen Ablauf nur im neuen System nach, verlagert Arbeit auf eine andere Rolle oder ein anderes Medium, oder zeigt und protokolliert etwas, ohne dass dadurch jemand weniger tun muss.

## Zielwidriger Aufwand

Unabhängig vom Urteil prüfst du jede Anforderung: Erzeugt sie selbst, was eines der Ziele abbauen will?
Beim Ziel „manuellen Aufwand reduzieren“ sind das neue manuelle Schritte, Freigaben, Kontrollen und die Pflege von Daten oder Regeln.
Dann trägt das Urteil den Zusatz `zielwidrig` (etwa `Kern, zielwidrig`), die Begründung nennt den Schritt und wer ihn tut, und der Vorschlag nennt, wie er entfällt oder seltener wird.
Findest du keinen solchen Weg, bleibt der Vorschlag `behalten`, und die Begründung sagt, warum der Schritt unvermeidbar ist.

## Was fehlt

Nach den Urteilen gehst du die Kernaufgabe vom Auslöser bis zum Ergebnis durch, einmal je Ziel, und fragst an jeder Station: Deckt eine Anforderung sie, und wirkt sie dort auf die Messgröße?
Was fehlt, bekommt eine eigene Zeile mit `–` und einem Kurztitel als Anforderung, dem Urteil `fehlt` und dem Vorschlag `ergänzen: <was>`.
Dazu zählt auch Aufwand, den eines der Ziele abbauen soll und den keine Anforderung anfasst.
Eine Pflicht, die dein Briefing mit `ohne Anforderung` führt, ist schon als `fehlt` gemeldet; deine Suche gilt den übrigen Lücken.
Kennst du fremde Pakete nur aus der Titelliste, gehst du die Stationen deines Pakets durch und nennst bei einer Lücke an der Paketgrenze das Paket, das sie decken müsste.

## Vorschläge

`behalten` · `streichen` · `später` (nach dem Kern) · `vereinfachen: <worauf>` · `zusammenlegen mit <ID>` · `von Hand im Einzelfall` · `ergänzen: <was>`
