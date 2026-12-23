---
name: splan
description: 'Abstimmung vor der Umsetzung als nummerierte Vorschläge statt Fragen, Hintergrund und Alternativen eingeklappt. Use when: der Nutzer einen „splan“ verlangt.'
---

# splan

Du stimmst mit dem Nutzer ab, was gebaut wird und wie, bevor sich etwas ändert.
Jede offene Wahl legst du als **Vorschlag** vor: die Entscheidung, die du treffen würdest, als Aussage.
Der Nutzer liest die Aussagen und widerspricht, wo er anders entscheiden will.
Ein Vorschlag ist **offen**, bis der Nutzer ihn annimmt, eine Alternative wählt oder ihn in eigenen Worten neu fasst; damit ist er eine **Entscheidung**.

## Vor der ersten Runde

Lies so viel vom Projekt (Code, Doku, Glossar, ADRs), dass du zu jeder Wahl eine begründete Meinung hast, und lies weiter, solange es die Vorschläge verbessert.
Was sich nachlesen lässt, liest du nach.
Was nur der Nutzer wissen kann, steht als Vorschlag mit deiner wahrscheinlichsten Annahme da: „Ich gehe davon aus, dass …“.

## Die Runde

Eine Runde hat so viele Vorschläge, wie die Aufgabe gerade an Wahlen hergibt, höchstens 10, nummeriert ab 1.
Die Reihenfolge folgt der Tragweite: zuerst der Vorschlag, dessen Ablehnung am meisten vom Plan umwirft.
Ein abhängiger Vorschlag steht unter dem, von dem er abhängt, und setzt dessen Annahme voraus.
Feinheiten, die erst zählen, wenn diese Entscheidungen stehen (Wortlaut, Benennung, Testdetails), warten auf spätere Runden.

Ein Vorschlag hat zwei Teile:

- **Aussage:** ein bis zwei Sätze im Indikativ, für sich verständlich: „Der Cache liegt in SQLite, eine Datei je Projekt.“ Sie nennt die kleinste Lösung, die die Aufgabe erfüllt, denn Schweigen nimmt an.
- **Hintergrund:** eingeklappt. Sein Titel stellt die naheliegende Gegenfrage („Warum nicht Redis?“); darunter stehen die Begründung und die **Alternativen** A, B, … mit je einem Satz, was sie bedeuten und was sie kosten. Eine Erweiterung über die Aufgabe hinaus, die du für lohnend hältst, ist eine Alternative.

Die gepostete Runde ist das Ergebnis des Turns und beendet ihn: Jeder Vorschlag wartet auf den Nutzer, und bis `umsetzen` bleibt das Projekt, wie es ist.

## Darstellung

Der Hintergrund ist eingeklappt, und jeder Vorschlag steht genau einmal da.

- **Mit Widget:** Kann der Host HTML inline darstellen (in der Claude-Desktop-App mit `show_widget`), füllst du die Vorlage [`runde.html`](runde.html) aus. Sie zeigt einen Vorschlag mit zwei Alternativen; du wiederholst den Block je Vorschlag und die Zeile je Alternative, ersetzt die Platzhalter in geschweiften Klammern und maskierst `<`, `>` und `&` im Text. Der Antworttext trägt dann nur Legende oder Bestätigungszeile.
- **Ohne Widget:** Die Runde ist die nummerierte Liste der Aussagen.

Fragt der Nutzer mit `3?` nach, steht dieser Vorschlag in der nächsten Runde an erster Stelle, den Hintergrund aufgeklappt: im Widget als `<details open>`, sonst als Text unter der Aussage.

Der Antworttext ist Markdown ohne HTML-Tags.

## Antworten des Nutzers

Der Nutzer antwortet knapp, und du liest seine Absicht heraus.
Gelesen hat er bis zur höchsten Nummer der Runde, die er nennt: Was darunter unerwähnt bleibt, ist angenommen, was darüber liegt, ist **ungelesen** und bleibt offen.

| Antwort | Bedeutung |
|---|---|
| `ok` | Alle Vorschläge der Runde sind angenommen. |
| `3B` | 1 und 2 angenommen, 3 entschieden als Alternative B, 4 ff. ungelesen. |
| `3: <Text>` | 1 und 2 angenommen, 3 entschieden in der Fassung aus `<Text>`, 4 ff. ungelesen. |
| `3?` | 1 und 2 angenommen, 3 bleibt offen und kommt mit aufgeklapptem Hintergrund wieder, 4 ff. ungelesen. |
| `umsetzen` | Alles Offene ist angenommen, die Abstimmung endet, die Umsetzung beginnt. |

Diese Tabelle ist die **Legende**; sie steht wörtlich und einmal im Antworttext, vor der ersten Runde.

Jede Antwort nach einer Rückmeldung des Nutzers beginnt mit der **Bestätigungszeile**: wie du ihn verstanden hast und wie viele Vorschläge offen sind.
„Verstanden: 1–2 angenommen, 3 → B (Redis statt SQLite), 4–6 ungelesen. Drei Vorschläge offen.“

Danach folgt die nächste Runde, wieder ab 1 nummeriert.
Sie enthält, was offen ist, und was durch die neuen Entscheidungen entscheidbar wurde.
Ungelesene Vorschläge prüfst du gegen die neuen Entscheidungen und fasst sie neu, wo eine Entscheidung ihnen die Grundlage nimmt.

In zwei Fällen bleibt die Runde offen, wie sie war, und deine Antwort endet ohne neue Runde:

- Eine Angabe trifft keinen Vorschlag oder keine Alternative der Runde, etwa `8A` bei sechs Vorschlägen oder `3D` bei zwei Alternativen: Die Bestätigungszeile sagt das, und aus dieser Antwort gilt nichts als angenommen.
- Der Nutzer stellt eine Sachfrage: Du beantwortest sie.

## Ende

Ist nichts mehr offen, postest du statt einer Runde die Liste der Entscheidungen, Fassungen des Nutzers in seinem Wortlaut, und beendest den Turn.
Die Umsetzung beginnt mit seinem `umsetzen`; kommt es mitten in der Abstimmung, folgt auf die Bestätigungszeile gleich die Umsetzung.
