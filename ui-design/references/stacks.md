# Tokens je Stack

Wie die semantischen Tokens aus Phase 2 im jeweiligen Stack landen. Vorrang hat immer, was das Projekt bereits nutzt; die genaue API einer Bibliothek prüfst du in deren installierter Version.

| Stack | Ort der Tokens | Hinweis |
|---|---|---|
| **CSS / beliebiges Web** | CSS Custom Properties auf `:root`, Dark Mode über `[data-theme="dark"]` oder `@media (prefers-color-scheme: dark)` | Komponenten lesen nur `var(--color-…)`. |
| **Tailwind CSS v4** | `@theme { --color-primary: …; }` in der CSS-Datei | Theme-Variablen erzeugen die Utilities (`bg-primary`). Projekte auf v3 nutzen stattdessen `tailwind.config.*` → `theme.extend`. |
| **shadcn/ui** | CSS-Variablen in der globalen CSS (`--background`, `--foreground`, `--primary`, …), mit `.dark`-Klasse | Farben dort ändern statt in den Komponenten; die Komponenten liegen im Projekt und gehören dir. |
| **React Native / Expo** | Theme-Objekt in einer Datei, Zugriff per Context oder Hook, `useColorScheme()` für Dark Mode | Größen in dp; Touch-Ziele über `hitSlop` vergrößern. |
| **Flutter** | `ThemeData` mit `ColorScheme.fromSeed` bzw. eigenem `ColorScheme`, `TextTheme`; eigene Tokens als `ThemeExtension` | `Theme.of(context)` statt fester Farben. |
| **SwiftUI** | Farben im Asset-Katalog mit Light/Dark-Varianten, Schriften über Dynamic-Type-Stile (`.body`, `.headline`) | Dynamic Type nicht mit festen Punktgrößen aushebeln. |
| **Jetpack Compose** | `MaterialTheme(colorScheme, typography, shapes)`, eigene Tokens per `CompositionLocal` | `MaterialTheme.colorScheme.primary` statt `Color(0xFF…)`. |
| **WPF** | `ResourceDictionary`, Zugriff per `DynamicResource` | Hochkontrastmodus von Windows mitdenken. |
| **WinUI 3** | `ResourceDictionary` mit `ThemeDictionaries` (Light/Dark/HighContrast), Zugriff per `{ThemeResource}` | Systemfarben über `ThemeResource` statt fester Werte. |
