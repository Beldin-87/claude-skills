# Barrierefreiheit

Zielniveau ist WCAG 2.2 Stufe AA. Es schließt die WCAG-2.1-AA-Anforderungen ein, auf denen EN 301 549 und damit BFSG und BITV beruhen. Die Nummern verweisen auf die Erfolgskriterien.

## Kontrast

| Was | Mindestkontrast | Kriterium |
|---|---|---|
| Normaler Text | 4,5 : 1 | 1.4.3 |
| Großer Text (ab 24 px, oder ab ca. 18,7 px fett) | 3 : 1 | 1.4.3 |
| UI-Komponenten (Rahmen von Eingabefeldern, Icons mit Funktion, Fokusring) und informative Grafik | 3 : 1 gegen die Umgebung | 1.4.11 |
| Deaktivierte Elemente, reine Dekoration, Logos | keine Vorgabe | – |

Platzhaltertext in Feldern ist Text und braucht 4,5 : 1, ersetzt aber nie das Label.

## Bedienung

- **Tastatur:** Alles Bedienbare ist per Tab erreichbar und per Enter/Leertaste auslösbar, in sinnvoller Reihenfolge (2.1.1, 2.4.3). Dialoge halten den Fokus, Escape schließt sie, danach kehrt der Fokus zum Auslöser zurück.
- **Fokus sichtbar** (2.4.7) und nicht vollständig von Sticky-Headern oder Bannern verdeckt (2.4.11); besser ist ganz sichtbar. Gestaltet mit `:focus-visible`, etwa 2 px Ring mit Abstand und 3 : 1 Kontrast.
- **Zielgröße** mindestens 24 × 24 CSS-px oder genug Abstand (2.5.8). Empfohlen für Touch: 44 × 44 pt (Apple HIG) bzw. 48 × 48 dp (Material).
- **Ziehen** hat eine Alternative mit einfachem Klick (2.5.7).
- **Semantik zuerst:** `<button>` für Aktionen, `<a>` für Navigation, echte Überschriftenhierarchie, Landmarks (`header`, `nav`, `main`). ARIA nur, wo HTML nicht reicht.

## Inhalt und Darstellung

- **Zoom und Reflow:** Bei 200 % Text-Zoom (1.4.4) und bei 320 CSS-px Breite (1.4.10) geht nichts verloren und es entsteht kein horizontales Scrollen, außer bei Datentabellen, Landkarten, Diagrammen und Toolbars.
- **Textabstände** dürfen vom Nutzer erhöht werden, ohne dass Inhalt abgeschnitten wird (1.4.12): keine festen Höhen für Textcontainer.
- **Bilder:** informative Bilder mit sinnvollem `alt`, dekorative mit `alt=""`. Icon-Buttons ohne Text bekommen einen zugänglichen Namen (1.1.1, 4.1.2).
- **Farbe** ist nie das einzige Unterscheidungsmerkmal (1.4.1).
- **Bewegung:** nichts blinkt öfter als dreimal pro Sekunde (2.3.1); Karussells und Autoplay lassen sich pausieren (2.2.2); `prefers-reduced-motion` wird respektiert.
- **Sprache** der Seite im `lang`-Attribut (3.1.1).

## Formulare

- Jedes Feld hat ein sichtbares, verknüpftes Label (1.3.1, 3.3.2).
- Fehler werden in Textform beim Feld genannt, mit Lösungshinweis (3.3.1, 3.3.3), und per `aria-describedby` verknüpft.
- `autocomplete`-Attribute für persönliche Daten (1.3.5).
- Bereits eingegebene Daten werden im selben Vorgang nicht erneut abgefragt (3.3.7).
- Anmeldung ohne kognitiven Test: Einfügen in Passwortfelder und Passwortmanager funktionieren (3.3.8).
