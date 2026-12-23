# Design-Richtung

Nachschlagewerk für Phase 1, Schritt 3. Jede Wahl folgt aus dem Kontext; ein Stil, der nur gut aussieht, aber nicht zur Nutzungssituation passt, ist die falsche Wahl.

## Stile

| Stil | Merkmale | Passt zu | Passt schlecht zu |
|---|---|---|---|
| **Klar & funktional** | viel Weißraum, neutrale Flächen, eine Akzentfarbe, dezente Schatten | SaaS, Tools, Admin, Dokumentation | Marken mit starkem Charakter |
| **Datendicht** | kompakte Abstände, Tabellen, Monospace für Zahlen, gedämpfte Farben, Farbe nur als Signal | Dashboards, Finanzen, Monitoring, interne Tools | Marketing, Erstnutzer |
| **Editorial** | Serif-Headlines, großzügige Typo-Skala, schmale Textspalte, wenig Dekoration | Blogs, Magazine, Portfolios, Kultur | dichte Arbeitsoberflächen |
| **Warm & zugänglich** | runde Ecken (12–20 px), weiche Farben, freundliche Sans, Illustrationen | Gesundheit, Bildung, Consumer-Apps, Community | Behörden, Enterprise-Sicherheit |
| **Seriös & vertrauensbildend** | gedeckte Blau-/Grüntöne, klare Hierarchie, kleine Radien, keine Effekthascherei | Banken, Versicherung, Recht, Verwaltung | Gaming, Lifestyle |
| **Bold & expressiv** | große Typo, kräftige Kontraste, asymmetrische Raster, starke Farbe | Landingpages, Events, Kreativagenturen | Formulare, Daten |
| **Dunkel & technisch** | dunkle Flächen, ein leuchtender Akzent, Monospace-Details, feine Linien | Entwickler-Tools, Terminals, Security, KI-Produkte | ältere Zielgruppen, lange Lesetexte |
| **Luxus & reduziert** | viel Leerraum, dünne Serifs oder Versalien mit Laufweite, Schwarz/Weiß plus ein Metallton | Mode, Premium-Produkte, Hotels | preissensible Massenprodukte |
| **Verspielt** | kräftige Farben, Formen, Mikroanimationen, informelle Sprache | Kinder, Spiele, Social, Onboarding | ernste Kontexte |

Mischst du zwei Stile, bestimmt einer die Struktur (Raster, Dichte) und der andere nur Details (Farbe, Schrift).

## Farbpalette aufbauen

1. **Eine Primärfarbe** aus Marke oder Tonalität. Erzeuge daraus eine Rampe von 50 bis 950 in 11 Stufen, gleichmäßig in der Helligkeit; OKLCH liefert gleichmäßigere Stufen als HSL.
2. **Eine Neutral-Rampe**, leicht in Richtung der Primärfarbe getönt (Chroma ca. 0,005–0,02), statt reinem Grau. Sie trägt Text, Flächen und Linien: das meiste der Oberfläche.
3. **Semantische Farben:** success (grün), warning (gelb/orange), danger (rot), info (blau). Jede braucht eine Variante für Text auf hellem und eine für Text auf dunklem Grund.
4. **Verteilung:** etwa 60 % Neutralflächen, 30 % Sekundärflächen, 10 % Akzent. Die Primärfarbe gehört der primären Aktion.
5. **Dark Mode** als eigene Zuordnung der semantischen Tokens, keine Invertierung: Flächen in dunklem Neutral (nicht #000), Text in hellem Neutral (nicht #fff), Primärfarbe eine bis zwei Stufen heller, Schatten durch hellere Flächen für erhöhte Ebenen ersetzt.
6. **Kontrast prüfen** für jedes Text-Hintergrund-Paar und jede Komponente gegen ihre Umgebung, Werte in [`accessibility.md`](accessibility.md).

## Schriftpaare

Alle hier genannten Schriften sind frei lizenziert (SIL OFL) und über Google Fonts verfügbar. Bevorzuge Selbst-Hosting über das Projekt, wenn Datenschutz (DSGVO) eine Rolle spielt.

| Headline | Text | Charakter |
|---|---|---|
| Inter | Inter | neutral, funktional, sehr gute UI-Lesbarkeit |
| Geist | Geist | modern-technisch, mit Geist Mono als Partner |
| Space Grotesk | Inter | technisch mit Eigenheit |
| Manrope | Manrope | freundlich-geometrisch |
| Plus Jakarta Sans | Plus Jakarta Sans | warm, zeitgemäß, Consumer |
| IBM Plex Sans | IBM Plex Sans + IBM Plex Mono | seriös, technisch, gut für Daten |
| Fraunces | Inter | editorial mit Wärme |
| Playfair Display | Source Sans 3 | klassisch-elegant |
| DM Serif Display | DM Sans | Kontrastpaar aus einer Familie |
| Lora | Work Sans | ruhig, lesefreundlich, Blogs |
| Cormorant Garamond | Montserrat | Luxus, Mode |
| Nunito | Nunito | rund, verspielt, Kinder & Bildung |

Regeln: höchstens zwei Familien plus optional eine Monospace. Basisgröße für Fließtext im Web 16 px. Typo-Skala mit festem Verhältnis: 1,2 für dichte UIs, 1,25 für Standard, 1,333 bis 1,5 für Editorial und Landingpages. Zeilenhöhe 1,4–1,6 für Fließtext, 1,1–1,25 für Headlines. Zeilenlänge 45–75 Zeichen. Zahlen in Tabellen mit `font-variant-numeric: tabular-nums`.

## Dichte und Raster

- **Spacing-Basis** 4 px; alle Abstände sind Vielfache (4, 8, 12, 16, 24, 32, 48, 64). Dichte UIs nutzen eher 4–12, luftige eher 16–64.
- **Nähe zeigt Zugehörigkeit:** Abstand innerhalb einer Gruppe kleiner als zwischen Gruppen.
- **Container** für Lesetext so schmal, dass Zeilen 45–75 Zeichen haben (etwa `max-width: 65ch`), für App-Layouts 1200–1440 px, Dashboards dürfen die volle Breite nutzen.
- **Radius** einheitlich aus zwei bis drei Stufen (z. B. 4/8/16). Verschachtelte Ecken: innerer Radius = äußerer Radius minus Innenabstand.
- **Schatten** in zwei bis drei Höhenstufen, alle mit derselben Lichtrichtung.

## Bewegung

- Dauer: 100–200 ms für Mikrointeraktionen (Hover, Toggle), 200–350 ms für Übergänge (Dialog, Drawer), über 500 ms nur für bewusst inszenierte Momente.
- Easing: ease-out beim Erscheinen, ease-in beim Verschwinden; linear nur für Fortschritt und Endlosschleifen.
- Animiere `transform` und `opacity`; Layout-Eigenschaften (`width`, `top`) ruckeln.
- Bewegung erklärt etwas (Herkunft, Zustandswechsel, Ursache) oder entfällt.
- Bei `prefers-reduced-motion: reduce` ersetzt Überblenden oder sofortiger Wechsel die Bewegung (Pflicht laut `accessibility.md`).
