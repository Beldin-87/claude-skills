# Review-Checkliste

Die Gruppen sind nach Wirkung auf den Nutzer sortiert. Wo ein Punkt auf eine andere Datei verweist, gelten deren Regeln als Prüfmaßstab.

## 1. Barrierefreiheit
Prüfe jeden Abschnitt aus [`accessibility.md`](accessibility.md) einzeln: Kontrast, Bedienung, Inhalt und Darstellung, Formulare.

## 2. Funktion und Zustände
- Jede interaktive Komponente hat die relevanten Zustände aus Phase 2 (`SKILL.md`, „Jede Komponente mit allen Zuständen bauen“).
- Ladezustände sind sichtbar; Inhalte, die länger als ca. 300 ms brauchen, zeigen Skeleton oder Spinner mit fester Höhe.
- Leere Zustände erklären, was fehlt, und bieten die nächste Aktion an.
- Fehlerzustände sagen, was passiert ist und wie es weitergeht; Eingaben bleiben erhalten.
- Destruktive Aktionen verlangen Bestätigung oder lassen sich rückgängig machen.
- Lange Texte, große Zahlen und fehlende Bilder halten das Layout stabil.

## 3. Responsiv
- Bei 375 px, 768 px und 1280 px Breite funktioniert das Layout ohne horizontales Scrollen; bei 320 px gilt die Reflow-Regel aus `accessibility.md`.
- Jede Funktion ist auch ohne Hover erreichbar.
- Bilder haben `width`/`height` oder `aspect-ratio`, damit nichts springt.

## 4. Konsistenz
- Farben, Abstände, Radien, Schatten und Schriftgrößen kommen aus Tokens.
- Gleiche Dinge sehen überall gleich aus und heißen gleich (Buttons, Labels, Icons).
- Pro Ansicht gibt es genau eine primäre Aktion.
- Icons stammen aus einer Familie, in einheitlicher Größe und Strichstärke.
- Dark Mode, falls vorhanden: alle Flächen, Grafiken und Zustände sind abgedeckt.

## 5. Hierarchie und Typografie
- Die wichtigste Information jeder Ansicht ist in drei Sekunden erkennbar.
- Typografie folgt den Regeln unter „Schriftpaare“ in [`direction.md`](direction.md); Überschriften bilden eine logische Ebenenfolge.
- Abstände und Ausrichtung folgen „Dichte und Raster“ in `direction.md`; Kanten fluchten.

## 6. Bewegung und Performance
- Animationen folgen „Bewegung“ in `direction.md`.
- Core Web Vitals im grünen Bereich, soweit messbar: LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1.
- Bilder in modernen Formaten (AVIF/WebP), passend skaliert, unterhalb des Sichtbereichs lazy geladen.
- Schriften mit `font-display: swap` oder `optional`, nur die benötigten Schnitte.

## 7. Texte
- Buttons sagen, was passiert („Rechnung senden“ statt „OK“).
- Fehlermeldungen beschreiben das Problem sachlich und nennen den Ausweg.
- Begriffe sind in der ganzen UI einheitlich.
