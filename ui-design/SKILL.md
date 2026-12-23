---
name: ui-design
description: |
  Design-Entscheidungen und Design-Review für Benutzeroberflächen (Web, Mobile, Desktop).
  Use when: eine neue Seite, App oder Komponente gestaltet werden soll und Stil, Farben,
  Typografie oder Layout noch offen sind; ein Design-System oder Tokens angelegt werden;
  eine bestehende UI auf Qualität, Barrierefreiheit oder Konsistenz geprüft werden soll.
---

# UI-Design

Drei Phasen: **Brief** (entscheiden), **Umsetzung** (über Tokens anwenden), **Review** (gegen die Checkliste prüfen). Bei einem reinen Review-Auftrag springst du direkt zu Phase 3.

Der Skill bringt nur Wissen mit, keine Skripte, Pakete oder externen Dienste. Schriften und Bilder bindet das Zielprojekt nach seinen eigenen Regeln ein.

## Phase 1: Brief

1. **Bestand lesen.** Prüfe, was das Projekt schon festlegt: vorhandene Tokens, Theme-Dateien, `tailwind.config.*` oder `@theme`, CSS-Variablen, Komponentenbibliothek, Marken-Assets, bestehende Seiten. Gibt es ein Design-System, ist es die Vorgabe und du ergänzt nur Lücken.
2. **Kontext klären.** Produkttyp, Zielgruppe, Nutzungssituation (Desktop am Arbeitsplatz, Smartphone unterwegs), Tonalität und Stack. Fehlt etwas Entscheidendes und lässt es sich nicht aus dem Projekt ablesen, frage einmal gebündelt nach.
3. **Richtung festlegen.** Wähle mit [`references/direction.md`](references/direction.md) Stil, Palette, Schriftpaar, Dichte und Bewegung. Begründe jede Wahl mit dem Kontext aus Schritt 2. Für mehr Auswahl (fertige Paletten, Schriftpaare, Stack-Regeln) holst du dir Kandidaten aus der lokalen Design-Datenbank des Skills `ui-ux-pro-max`, ohne `--persist`, und übernimmst nur, was die Regeln aus `direction.md` und den Kontrast erfüllt.
4. **Brief schreiben.** Halte die Entscheidungen als kurzen Design-Brief fest:

   ```markdown
   ## Design-Brief: <Produkt>
   - Kontext: <Produkttyp, Zielgruppe, Nutzungssituation>
   - Stil: <Name> – <Begründung in einem Satz>
   - Farben: primary, neutral-Rampe, Akzent, success/warning/danger, je mit Hex oder OKLCH
   - Typografie: <Headline-Schrift> / <Text-Schrift>, Skala <Verhältnis>, Basisgröße
   - Dichte & Raster: <Spacing-Basis>, <Container-Breite>, <Radius>
   - Bewegung: <Dauer, Easing, Reduced-Motion-Verhalten>
   - Bewusst vermieden: <was nicht zum Kontext passt>
   ```

   Den Brief zeigst du im Chat. Als Datei (etwa `docs/design-brief.md`) legst du ihn nur an, wenn der Nutzer das will oder das Projekt solche Dokumente schon führt.

Fertig ist Phase 1, wenn jeder Punkt des Briefs einen konkreten Wert hat und alle Text-Hintergrund-Paare der Palette den Kontrast aus [`references/accessibility.md`](references/accessibility.md) erfüllen.

## Phase 2: Umsetzung

- **Tokens zuerst.** Lege die Entscheidungen des Briefs als Tokens an, in drei Ebenen: Basiswerte (`blue-600`), semantische Rollen (`color-primary`, `surface`, `text-muted`), bei Bedarf Komponenten-Tokens. Komponenten verwenden nur semantische Tokens. Wie das je Stack aussieht, steht in [`references/stacks.md`](references/stacks.md).
- **Jede Komponente mit allen Zuständen bauen:** default, hover, focus-visible, active, disabled, loading, leer, Fehler. Zustände, die es im Kontext nicht gibt, lässt du weg; die übrigen entstehen gleich mit der Komponente.
- **Mobile zuerst.** Baue für die schmalste Breite und erweitere mit Breakpoints nach oben.
- **Echter Inhalt.** Teste mit realistischen Texten: lange Namen, leere Listen, Übersetzungen, die 30 % länger sind.

Fertig ist Phase 2, wenn jeder Wert des Briefs als Token existiert, der Komponentencode Farben, Abstände, Radien, Schatten und Schriftgrößen nur über semantische Tokens bezieht und jede gebaute Komponente ihre relevanten Zustände hat.

## Phase 3: Review

Gehe [`references/review.md`](references/review.md) vollständig durch. Für jeden Punkt notierst du **erfüllt**, **verletzt** (mit Datei und Zeile oder Screenshot-Stelle) oder **nicht anwendbar**. Kann der Browser die UI des Projekts anzeigen, prüfst du sie dort bei den Breiten aus dem Abschnitt „Responsiv“ der Checkliste, statt nur den Code zu lesen.

Ergebnis ist eine Liste der Verstöße, sortiert nach Wirkung auf den Nutzer: zuerst Barrierefreiheit und kaputte Funktion, dann Konsistenz, zuletzt Feinschliff. Fertig ist das Review, wenn jeder Punkt der Checkliste ein Urteil hat.
