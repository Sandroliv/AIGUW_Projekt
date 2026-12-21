# Dataset

## Dataset 1: ich selbst

30 eigene Fotos für das erste LoRA (siehe Kapitel 1 im [README](../README.md)), Trigger-Wort `draifge456`, ausführliche Captions in ganzen Sätzen. Die Fotos liegen im Ordner [`Training 1/`](Training%201/). Auszug: [`uebersicht.jpg`](uebersicht.jpg) (vier Fotos mit Captions, Screenshot aus dem AI Toolkit).

Rückblickend war das Dataset zu einseitig: fast nur Partyfotos bei Nacht mit Blitz oder farbigem Licht. Diesen Look hat das Modell mitgelernt.

## Dataset 2: Feuer-Auge (trainiert)

- 8 Bilder, Trigger-Wort `adfgadgsdfg`, Captions in ganzen Sätzen mit `adfgadgsdfg style:` am Anfang
- Eigene Bilder: Skizze aus dem Animatic, Outputs aus Workflow 05 und 12
- Aufgefüllt mit Referenzbildern aus dem Web (digitale Augen, Lichtwirbel, Lichtringe), weil ich nur wenige eigene Bilder hatte. Diese sind nicht im Repo.
- Auszug mit den eigenen Bildern: [`uebersicht_feuerauge.jpg`](uebersicht_feuerauge.jpg). Die eigene Skizze und das finale Bild liegen im Ordner [`Training 2/`](Training%202/).

## Für einen nächsten Durchgang

Ziel: nur eigene Bilder in einem einheitlichen Look, erzeugt mit [Workflow 12](../workflows/12_step_by_step_ki.json).

- Schlitzpupille und Iris klar erkennbar, kein menschliches Auge, kein Rauschen
- Abwechslung bei dem, was **nicht** gelernt werden soll: Bildausschnitt, Raum, Grösse des Auges, Position der Figur
- ca. 20–40 Bilder, 1024×1024, PNG, pro Bild eine gleichnamige `.txt`-Caption mit dem Trigger-Wort am Anfang
