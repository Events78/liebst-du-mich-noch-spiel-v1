# Liebst du mich noch? Das Spiel · Version 1

Das Spiel zum Buch „Liebst du mich noch?“ von Holger (BeziehungsUpdate). Ein kooperatives Paarspiel: Beide spielen gemeinsam gegen die Schleife, das Muster, in das ein Paar immer wieder rutscht.

Version 1: die erste vollständige Fassung mit Kompassabend, Musterdetektiv, Gesprächstraining, Reparatur, Funkenrunden, Ereignissen, Saison, Bewunderungs-Bingo, Beziehungscheck und eigenen Kartenpaketen. Die überarbeitete Fassung liegt im Repository `liebst-du-mich-noch-spiel-v2`.

## Inhalt

| Datei oder Ordner | Inhalt |
|---|---|
| `index.html` | Die Online-App, eine einzelne Datei ohne Abhängigkeiten, läuft auch offline |
| `Liebst-du-mich-noch-Das-Spiel-V1.pdf` | Druckversion mit Anleitung, Spielplan, Karten und Arbeitsblättern |
| `quellcode/` | Kartentexte und Skripte, aus denen App und PDF erzeugt werden |
| `assets/` | Schriften (Fraunces, Plus Jakarta Sans, SIL Open Font License) und Logo |

Eingaben bleiben nur im Browser des jeweiligen Geräts (localStorage). Es werden keine Daten an einen Server geschickt.

## Online stellen mit GitHub Pages

1. Repository öffentlich stellen: Settings → General → Danger Zone → Change visibility.
2. Settings → Pages → Source „Deploy from a branch“, Branch `main`, Ordner `/ (root)`.
3. Nach ein bis zwei Minuten läuft das Spiel unter `https://events78.github.io/liebst-du-mich-noch-spiel-v1/`.

## Neu erzeugen

Voraussetzungen: Python 3, Node.js mit `playwright` und Chromium für das PDF.

```bash
python3 quellcode/build_app.py   # schreibt index.html
python3 quellcode/build.py       # schreibt quellcode/spiel.html
node quellcode/render.js         # erzeugt das Druck-PDF
```

Die Kartentexte stehen in `karten.py`, `extra.py`, `neu.py` und `eltern.py`. Eigene Karten lassen sich auch direkt in der App anlegen und als Paket exportieren.

## Hinweis

Das Spiel ersetzt keine Paarberatung und keine Therapie. Bei Gewalt, Drohungen oder Angst: Notruf 110, Hilfetelefon Gewalt gegen Frauen 116 016, Hilfetelefon Gewalt an Männern 0800 1239900.

Texte, Kartenideen und Logo © Holger, BeziehungsUpdate. Alle Rechte vorbehalten.
