# Feuer-Auge: auf dem Weg zum blinzelnden KI-Bild

**Name:** Sandro Fankhauser  
**Modul:** AIGUW, HSLU, 3. Semester (HS 2026)  
**Modell-Typ:** zwei LoRAs mit dem Ostris AI Toolkit: zuerst eines von mir selbst (Z-Image Turbo), zum Schluss eines vom Feuer-Auge (FLUX.1). Dazwischen ComfyUI-Workflows mit FLUX.2 Klein 4B, Z-Image Turbo und Wan 2.2 (Video).

![Titelbild: das Feuer-Auge im Raum, Final V2 aus Workflow 12](outputs/titelbild.jpg)

---

## 1. Idee & Kontext

Ich arbeite für das Modul MEN3 an einem gesellschaftskritischen Animatic, „Dream 2“. Darin steht eine kleine Figur in einem leeren Raum, und an der Rückwand öffnet sich ein riesiges Auge aus Feuer mit einer leuchtend grünen Schlitzpupille.

Mit diesem Auge wollte ich herausfinden, ob sich ein organischer, biologischer Aspekt mit einem digitalen Distortion-Effekt verbinden lässt. Daraus sind die Workflows in diesem Repo entstanden. Das Ziel: ein eigener, wiedererkennbarer Look mit warmem Nebel, Lichtstrahlen und feinen Linien am Rand des Auges. Und am Ende sollte das Auge blinzeln: Ein blinzelndes KI-Bild war das Ziel.

Angefangen habe ich aber ganz anders, nämlich mit einem LoRA von mir selbst. Wie ich von dort zum Feuer-Auge gekommen bin, erzählt Abschnitt 4.

![Ausgangsidee: Frames aus dem eigenen Animatic „Dream 2“](prozess/00-animatic.jpg)

---

## 2. Dataset

Ich habe zwei Datasets gebaut. Was dabei passiert ist, steht in der Geschichte in Abschnitt 4 (Kapitel 1 und 7).

| | Dataset 1: ich selbst | Dataset 2: Feuer-Auge |
|---|---|---|
| Anzahl Bilder | 30 | 8 |
| Quelle | eigene Fotos, fast nur Partyfotos bei Nacht | eigene Skizze und eigene Outputs aus Workflow 05 und 12, aufgefüllt mit Referenzbildern aus dem Web |
| Trigger-Wort | `draifge456` | `adfgadgsdfg` |
| Captioning | ganze Sätze, Trigger-Wort am Anfang | ganze Sätze, `adfgadgsdfg style:` am Anfang |

**Auszug Dataset 1** (Screenshot aus dem AI Toolkit, mit Captions):

![Dataset 1: vier der 30 Fotos mit Captions](dataset/uebersicht.jpg)

Alle Fotos von Dataset 1 liegen im Ordner [`dataset/Training 1/`](dataset/Training%201/), die eigenen Bilder von Dataset 2 in [`dataset/Training 2/`](dataset/Training%202/).

**Auszug Dataset 2** (nur die eigenen Bilder):

![Dataset 2: zwei eigene Outputs und die eigene Skizze](dataset/uebersicht_feuerauge.jpg)

<details>
<summary>Beispiel-Captions</summary>

```text
draifge456, A man wearing a black cap backwards and a black shirt stands in a dimly lit room with purple and pink neon lighting, concrete …
draifge456, Black and white photo of a man wearing a New York Yankees cap standing in front of a brick wall with a "Bakery 1900" sign, …
adfgadgsdfg style: A man standing in the center of a large, dimly lit concrete room with yellowish-brown walls and floor, facing a massive glowing …
adfgadgsdfg style: A tiny white human figure stands beneath a massive glowing orange eye …
```
</details>

**Kuratierung:** Bei Dataset 1 habe ich genommen, was ich an Fotos von mir hatte. Das war zu einseitig: fast nur Nacht, Blitzlicht und Partylicht. Bei Dataset 2 hatte ich zu wenige eigene Bilder und habe mit fremden Referenzen aufgefüllt. Das war zu gemischt. Mehr dazu weiter unten.

---

## 3. Training

| Parameter | Training 1: ich selbst | Training 2: Feuer-Auge |
|---|---|---|
| Basismodell | Z-Image Turbo | FLUX.1 |
| Tool | Ostris AI Toolkit | Ostris AI Toolkit |
| Hardware | NVIDIA-Blackwell-GPU über die Mediadock-Abteilung | NVIDIA-Blackwell-GPU über die Mediadock-Abteilung |
| Steps | 3000 | 3000 |
| Testbilder | 5 Prompts zu mehreren Zeitpunkten | 5 Prompts, 1024×1024, LoRA-Stärke 1.0, Seeds 42 bis 46 |

**Verlauf Training 1:** fünf Test-Prompts (Spalten) zu drei Zeitpunkten im Training (Zeilen):

![Testbilder Training 1](training/epochen-vergleich.jpg)

**Verlauf Training 2:** fünf Test-Prompts, zwei Zeitpunkte:

![Testbilder Training 2](training/testbilder-feuerauge.jpg)

Die Prompts und was bei jedem herauskam, stehen in Kapitel 1 und 7.

**Hardware für die Workflows:** ComfyUI auf einem internen HSLU-Server (NVIDIA RTX 5000 Ada, 32 GB VRAM), bedient über den Browser. Ich habe keinen Zugriff auf die Festplatte des Servers. Ich kann also keine eigenen Dateien oder Erweiterungen installieren, nur die eingebauten Standard-Nodes nutzen. Diese Einschränkung hat den ganzen Prozess geprägt (siehe Kapitel 4).

---

## 4. Iterationen: die Geschichte

```text
1 LoRA von mir → 2 Skizze + Z-Image → 3 FLUX.2 Klein (Workflow 05) → 4 Glitch als Python-Script → 5 alles mit KI (Workflow 12) → 6 Blinzeln (Workflow 16 und 17) → 7 LoRA vom Feuer-Auge
```

### Kapitel 1: Ein LoRA von mir selbst

Im Kurs geht es um das eigene Bildmodell, also habe ich genau damit angefangen: 30 Fotos von mir, ein LoRA auf Z-Image Turbo, 3000 Steps.

Das beste Ergebnis (Step 2500) sieht mir wirklich ähnlich:

![Bestes Ergebnis aus Training 1: Step 2500, Seed 43](training/bestes-ergebnis.jpg)

Viele andere Bilder waren aber seltsam. Das Modell hat nicht nur mein Gesicht gelernt, sondern auch den Look meiner Partyfotos: dunkel, unscharf, Blitzlicht. Und es hat mir fast immer ein Bier in die Hand gedrückt, obwohl ich gar kein Bier trinke. Sogar im Bier-Prompt ohne Trigger-Wort tauche ich auf. Die LoRA macht aus jedem „man“ mich.

![Verfluchte Bilder: Bier bei Step 1750 und 3000, kariertes Kleid bei Step 2750](training/cursed.jpg)

<details>
<summary>Die fünf Test-Prompts und was passiert ist</summary>

| Prompt | Was passiert |
|---|---|
| `draifge456 style: photo of a man, black background, medium shot, modeling clothing, studio lighting, white backdrop` | Ich bin erkennbar, aber es sieht aus wie ein Blitzfoto bei Nacht, nicht wie ein Studiofoto. |
| `draifge456 style: a man holding a sign that says, 'this is a sign'` | Bestes Ergebnis: Gesicht, Hoodie und Schrift stimmen. |
| `draifge456 style: a person, in a post empty world, with a badge key, in a leather jacket, in front of saurus eye, big red eye with cat pupils` | Das Auge dominiert, mein Gesicht verschwindet teilweise dahinter. |
| `A man is holding a beer in front of a pub.` (ohne Trigger-Wort) | Am Anfang nur Hand und Bier, später ich mit Bier (Step 1750 und 3000, Seed 45). |
| `draifge456` (nur Trigger-Wort) | Zuerst Hausfassaden und eine Vogelfigur, später ich in einem karierten Kleid (Step 2750, Seed 46). |

Die ersten beiden Prompts sind an die Beispiel-Prompts des Toolkits angelehnt, die anderen habe ich selbst geschrieben.
</details>

- **Beobachtung:** Technisch hat es funktioniert, aber ich hatte ein Modell von mir und keine Idee, wofür ich es einsetzen will.
- **Spur:** Ein Test-Prompt enthielt schon das „saurus eye“ aus meinem Animatic. Dieses Auge hat mich mehr interessiert als mein eigenes Gesicht.
- **Änderung:** Nicht mehr vom Dataset ausgehen, sondern von einer Idee mit Geschichte: dem Feuer-Auge.

### Kapitel 2: Die Skizze und ein Modell, das nicht zuhört

Meine Skizze ist ein Frame aus dem Animatic: ein Drahtgitter-Raum, eine kleine weisse Figur und ein gemaltes oranges Auge an der Wand. Der erste Versuch: die Skizze mit Z-Image Turbo „ausmalen“ lassen (img2img).

| Skizze | Z-Image img2img |
|---|---|
| ![Eigene Skizze](prozess/01-skizze.jpg) | ![Z-Image img2img aus der Skizze](prozess/02-zimage-img2img.jpg) |

- **Beobachtung:** Das Drahtgitter bleibt stehen, nur das Auge wird ausgemalt. Z-Image versteht keine Anweisungen wie „verwandle das Auge in …“ oder „lösche das weisse Element“. Es braucht eine Beschreibung des fertigen Bildes.
- **Änderung:** ein Modell suchen, das ein Bild nach Anweisung bearbeiten kann.

<details>
<summary>Technische Details</summary>

Z-Image Turbo, img2img auf ca. 1 Megapixel (1440×736), 8 Steps, cfg 1, res_multistep, denoise 0.6. Bei cfg 1 wirkt der negative Prompt gar nicht.
</details>

### Kapitel 3: FLUX.2 Klein versteht Anweisungen (Workflow 05)

FLUX.2 Klein 4B kann ein Bild mit einem Prompt in nur 4 Schritten gezielt verändern. Damit habe ich Workflow 05 gebaut: Aus der Skizze entsteht in Stufe 1 die Komposition mit Raum, Figur und Feuer-Auge.

![Stufe 1 aus Workflow 05](outputs/resultat-2.jpg)

> *Use the sketch in image 1 as the composition reference and keep its layout. A dark, empty room in perspective, a small lone human figure standing on the floor, looking up at a giant eye on the back wall. The eye is clean and clearly readable: an almond-shaped eye made of dense red-orange fire with a bright glowing neon green vertical slit pupil. …*

- **Beobachtung:** Raum, Figur und Auge stimmen zum ersten Mal. Was noch fehlt, ist der digitale Teil: der Glitch.

<details>
<summary>Technische Details</summary>

| Stufe | Modell | Einstellungen |
|---|---|---|
| 1 Komposition | FLUX.2 Klein 4B | 4 Steps, cfg 1, euler, Skizze als Bild 1, 1440×736 |
| 2 Auge nachbearbeiten (Inpainting) | Z-Image Turbo | 8 Steps, cfg 1, denoise 0.7 |
| 3 Vergrössern | – | 2× lanczos |
</details>

### Kapitel 4: Der Glitch als Python-Script, und warum es nicht ging

Für den digitalen Teil wollte ich einen echten Glitch-Effekt: RGB-Verschiebung, verschobene Bildstreifen, Scanlines und Regenbogen-Balken, nur am Rand des Auges. Dafür ist ein eigener ComfyUI-Node als Python-Script entstanden: [`workflows/custom_node/glitch_eye_fx.py`](workflows/custom_node/glitch_eye_fx.py).

**Das Problem:** Ein eigener Node funktioniert nur, wenn die Python-Datei im Ordner `ComfyUI/custom_nodes/` auf der Festplatte des Servers liegt und ComfyUI neu startet. Auf den HSLU-Server habe ich aber nur über den Browser Zugriff. Ich konnte die Datei also nirgends ablegen, und der Node liess sich nicht installieren.

**Glitch per Prompt.** Schon vor dem Script hatte ich FLUX.2 Klein den Glitch direkt malen lassen (Workflow 01). Dabei habe ich gelernt: Wer „Glitch“ als Objekt beschreibt, bekommt Bildschirme ins Bild. Man muss ihn als Textur beschreiben (*horizontal displacement stripes, RGB split*). Kontrollierbar war das aber nicht, deshalb ja das Script.

| Grünes Glitch-Auge | Feuer-Auge mit Glitch-Rand, zwei Varianten |
|---|---|
| ![Glitch-Auge per Prompt](prozess/03-glitch-auge.jpg) | ![Feuer-Auge mit Glitch per Prompt](prozess/05-workflow05-varianten.jpg) |

**Plan B: Glitch mit Standard-Nodes.** Als das Script nicht lief, habe ich den Effekt nur mit eingebauten Nodes nachgebaut (Workflows 06 bis 11). Die Workflows wurden riesig (bis zu 680 Nodes), die Effekte wirkten starr, und echtes Pixel-Sorting geht so gar nicht. Diese Workflows sind deshalb nicht im Repo.

- **Änderung:** zwei Entscheidungen. Erstens ein neuer Look: weg vom harten Glitch, hin zu warmem Nebel, Lichtstrahlen und feinen Linien. Zweitens ein neuer Ansatz: den Look mit KI und Referenzbildern erzeugen statt mit Node-Mathematik.

### Kapitel 5: Alles mit KI, Schritt für Schritt (Workflow 12)

Workflow 12 ist das Herzstück. Er macht aus dem Bild von Kapitel 3 in fünf Schritten das fertige Bild, alles mit FLUX.2 Klein und in einem Durchlauf. Jeder Schritt kümmert sich um genau eine Sache. Den Look liefern Referenzbilder, die Prompts sind kurz und neutral.

| Schritt | Was passiert | Prompt (gekürzt) |
|---|---|---|
| 1 | Feuer-Auge ausarbeiten | *Turn the sketch in image 1 into a finished, detailed image …* |
| 2 | Nebel und Licht | *Keep image 1 exactly. Apply the light and atmosphere of image 2 and image 3 around the eye …* |
| 3 | Linien und Körnung am Rand | *Keep image 1 exactly. Apply the texture of image 2 and image 3 to the outer edge of the eye …* |
| 4 | Licht und Farben vereinheitlichen | *Keep image 1 exactly and turn it into one coherent image …* |
| 5 | Vergrössern und Details | 2× auf 2880×1472 px, leichter Detail-Durchgang |

- **Schutz fürs Auge:** Nebel und Linien in den Schritten 2 und 3 drohen das Auge zu zerstören. Deshalb hat der Workflow einen automatischen Pupillenschutz: Er erkennt die grüne Pupille selbst und setzt sie nach Schritt 2 und 3 wieder ein, Pixel für Pixel.
- **Problem:** Trotzdem zerfloss das Auge in meiner ersten guten Version („Potenzial V1“) zu einem weissen Lichtfleck.
- **Überraschung:** Die Metadaten der Bilder zeigen, dass „Potenzial V1“ und die finale Version mit genau denselben Einstellungen liefen, beide mit Pupillenschutz. Der einzige Unterschied war der Zufallswert (Seed). Ob das Auge gelingt, hing also auch am Glück. Deshalb gehört es zum Workflow, mehrere Varianten laufen zu lassen und die beste auszuwählen.

| Potenzial V1: gleiche Einstellungen, anderer Seed | Final V2, vor der Farbanpassung |
|---|---|
| ![Potenzial V1](prozess/06-potenzial-v1.jpg) | ![Final V2 vor der Farbanpassung](prozess/07-step5-vor-farbanpassung.jpg) |

Die Referenzbilder im finalen Durchlauf waren Screenshots aus dem Web und sind deshalb nicht im Repo. Als eigene Alternative für die Linien habe ich eine Leiterbahn-Textur erzeugt: [`workflows/leiterbahn_textur.png`](workflows/leiterbahn_textur.png).

<details>
<summary>Technische Details zum finalen Durchlauf</summary>

| | Step 1 | Step 2 | Step 3 | Step 4 | Step 5 |
|---|---|---|---|---|---|
| Seed | 25983238573937 | 578474266973997 | 708772697172454 | 798486591764696 | -970595391785311 |
| Sampler | euler, 4 Steps, cfg 1 | euler, 4 Steps, cfg 1 | euler, 4 Steps, cfg 1 | euler, 4 Steps, cfg 1 | euler/simple, 8 Steps, denoise 0.3 |

Bild 1 war `05_stufe1_komposition_00001_.png` aus Workflow 05. Arbeitsbild 1 Megapixel. Pupillenschutz: Grün-Kanal minus Rot-Kanal, Schwelle 0.15, um 90 px erweitert. Farbanpassung: Wärme 1, Glow 1, Kontrast 0.1, Schärfe 0.3. Ein Latent-Batch grösser als 1 führte auf dem Server zu einem Fehler, deshalb laufen Varianten über den Batch Count im Run-Menü.
</details>

### Kapitel 6: Das Auge soll blinzeln

Jetzt sollte das Bild lebendig werden. Mit Wan 2.2 (Bild zu Video) wird das fertige Bild zum ersten Frame eines Videos. Damit das Auge blinzelt, setze ich ein Video eines blinzelnden menschlichen Auges hinein. Wie stark dieses Video wirkt, steuert ein Regler, den ich „VIDEO-TREUE“ genannt habe.

**Problem 1: Rauschen.** Mit sogenannten Speed-LoRAs, die das Video schneller berechnen sollen, wurde es auf dem Server körnig, im schlimmsten Fall zu reinem Rauschen. Ohne sie und mit mehr Rechenschritten wurde das Bild sauber.

| Mit Speed-LoRA | Schlimmster Fall | Ohne Speed-LoRA |
|---|---|---|
| ![Mit Speed-LoRA](prozess/08-mit-speedlora.jpg) | ![Reines Rauschen](prozess/09-speedlora-reines-rauschen.jpg) | ![Ohne Speed-LoRA](prozess/10-ohne-speedlora.jpg) |

**Problem 2: Mit Prompt allein blinzelt nichts.** Egal wie genau der Prompt das Blinzeln beschreibt, Wan 2.2 bewegt nur die Pupille. Bei niedriger VIDEO-TREUE (6) bleibt das Feuer-Auge schön, blinzelt aber kaum.

![VIDEO-TREUE 6: Feuer-Auge bleibt, blinzelt aber kaum](prozess/11-workflow17-feuerauge.jpg)

**Problem 3: Das menschliche Auge schlägt durch.** Bei VIDEO-TREUE 8 blinzelt das Auge, sieht dann aber aus wie das menschliche Auge aus dem Video. Zwischen „blinzelt nicht“ und „wird menschlich“ lagen nur zwei Stufen.

![VIDEO-TREUE 8: das menschliche Auge schlägt durch](prozess/12-workflow17-menschliches-auge.gif)

- **Ergebnis:** Das Ziel, ein blinzelndes Feuer-Auge, habe ich noch nicht ganz erreicht. Was funktioniert, ist eine blinzelnde Pupille: Sie zieht sich zusammen und weitet sich, die Glut pulsiert, und das Feuer-Auge bleibt dabei sauber (Video unter Resultate). Für ein echtes Lidschlag-Blinzeln bräuchte es einen anderen Ansatz.

<details>
<summary>Technische Details</summary>

Wan 2.2 I2V 14B fp8 (high und low noise), 832×432, 81 Frames, ca. 24 fps (übernommen vom Bewegungsvideo), 3,4 Sekunden. Saubere Einstellung: ohne Speed-LoRA, 20 Steps, Wechsel high → low bei Step 10, cfg 3.5, shift 5. Die Speed-LoRAs (lightx2v, 4 Steps) liefen mit 6 Steps und cfg 1. VIDEO-TREUE bestimmt, bei welchem Step der Sampler einsteigt (0 = reines Bild-zu-Video).
</details>

### Kapitel 7: Zurück zum Training, ein LoRA vom Feuer-Auge

Am Anfang hatte ich ein Dataset ohne Idee. Jetzt hatte ich eine Idee, aber kaum ein Dataset. Ich habe es trotzdem versucht: ein zweites LoRA auf FLUX.1, trainiert auf 8 Bildern. Darunter meine eigenen Feuer-Augen, aufgefüllt mit Referenzbildern aus dem Web.

![Testbilder des Feuer-Auge-LoRA](training/testbilder-feuerauge.jpg)

- **Beobachtung:** Feuer und grüne Pupille sind in jedem Testbild da, einmal entsteht sogar der ganze Raum mit Nebel wieder. Aber 8 gemischte Bilder sind zu wenig: Glitch und ein halb geschlossenes Auge aus den Prompts kommen nie an, die Pupille wird oft rund, und ein Bild kippt in einen Comic-Stil.
- **Fazit:** Es war spannend zu sehen, wohin die Reise führt. Für ein gutes LoRA brauche ich mehr eigene Bilder in einem einheitlichen Look. Genau die kann ich jetzt mit Workflow 12 erzeugen.

<details>
<summary>Die fünf Test-Prompts und was passiert ist</summary>

| Seed | Prompt | Was passiert |
|---|---|---|
| 42 | `adfgadgsdfg, extreme close-up of a fiery eye, glowing green vertical slit pupil, iris of swirling flames, glitch distortion on the rim, black background, front view` | Rundes Feuer-Auge, frontal. Der Glitch fehlt. |
| 43 | `adfgadgsdfg, a giant fire eye embedded in a stone wall, green glowing slit pupil, warm fog in a dim room, wide shot` | Am nächsten an meinem Projekt: Raum, Nebel, Auge an der Wand. |
| 44 | `adfgadgsdfg, a fiery eye seen from a three-quarter angle, green slit pupil glowing softly, embers drifting around it, dark smoky background, cinematic lighting` | Schräge Ansicht mit Rauch, die Pupille wird teilweise rund. |
| 45 | `adfgadgsdfg, a fiery eye half closed, green slit pupil narrowed, flickering flames around the edge, digital glitch lines, moody low key light` | Nicht halb geschlossen, Pupille rund. |
| 46 | `adfgadgsdfg, a fiery eye looking to the side, green slit pupil, flames bright orange and red, pixel glitch fragments at the rim, neutral gray background, sharp focus` | Der graue Hintergrund kippt das Bild in einen Comic-Stil. |

Im Raster stehen die Bilder nicht in dieser Reihenfolge. Ich habe sie nach Bildinhalt zugeordnet.
</details>

---

## 5. Resultate & Workflow

**Ausgewählte Outputs:**

![Resultat 1: Detail des Feuer-Auges aus Final V2](outputs/resultat-1.jpg)
*Detail aus Final V2 (Workflow 12) in Originalauflösung: Schlitzpupille, Iris und die Linien am Rand*

![Resultat 2: Komposition aus Stufe 1 von Workflow 05](outputs/resultat-2.jpg)
*Stufe 1 aus Workflow 05: Raum, Figur und Feuer-Auge aus der Skizze. Dieses Bild war der Ausgangspunkt für Workflow 12.*

**Video:** die blinzelnde Pupille im Raum (Workflow 16, die Vorstufe von Workflow 17, ohne Speed-LoRA). Die Pupille zieht sich zusammen und weitet sich, die Glut pulsiert ([`outputs/video-blinzeln.mp4`](outputs/video-blinzeln.mp4)).

![Video aus dem Raum](outputs/video-blinzeln.gif)

**Workflows:** nur die, die in der Geschichte vorkommen. Bedienung in [`workflows/README.md`](workflows/README.md).

| Datei | Kapitel | Zweck |
|---|---|---|
| [`05_skizze_feuerauge_glitch.json`](workflows/05_skizze_feuerauge_glitch.json) | 3 | Skizze → Feuer-Auge |
| [`custom_node/glitch_eye_fx.py`](workflows/custom_node/glitch_eye_fx.py) | 4 | Eigener Glitch-Node, auf dem Server nicht installierbar |
| [`12_step_by_step_ki.json`](workflows/12_step_by_step_ki.json) | 5 | Hauptworkflow: fünf KI-Schritte zum fertigen Bild |
| [`17_auge_blinzeln.json`](workflows/17_auge_blinzeln.json) | 6 | Auge im Raum blinzeln lassen |
| [`13_allgemein_ki.json`](workflows/13_allgemein_ki.json) | 7 | Wie Workflow 12, aber für jedes Motiv und mit Platz für ein eigenes LoRA |

**Modell-Dateien:** Die beiden LoRAs werden nicht veröffentlicht.

---

## 6. Learnings

- **Erst die Idee, dann das Dataset.** Ein LoRA von mir ohne Ziel hat nicht weitergeführt. Mit einer klaren Szene vor Augen wurde jeder Schritt überprüfbar.
- **Ein Dataset bringt mehr mit, als man denkt.** Aus Partyfotos lernt das Modell auch Partylicht und Bier. Und aus 8 gemischten Bildern lernt es die Mischung, nicht meinen Look.
- **Die Infrastruktur bestimmt die Werkzeuge.** Ohne Zugriff auf die Server-Festplatte war mein eigener Python-Node nutzlos. Was auf dem Server nicht läuft, gibt es nicht.
- **KI statt Node-Mathematik.** Referenzbilder und kurze Prompts haben den Look zuverlässiger erzeugt als Workflows mit Hunderten Nodes.
- **Ein Schritt, eine Aufgabe.** Nebel, Linien und Körnung getrennt anwenden, sonst vermischen sich die Referenzen.
- **Schützen statt hoffen.** Was gleich bleiben muss, hält eine automatische Maske besser fest als jeder Prompt. Und trotzdem entscheidet der Seed mit.
- **Beim Video ist die Balance heikel.** Ohne Bewegungsvideo blinzelt nichts, mit zu viel davon wird das Feuer-Auge menschlich. Und Speed-LoRAs können ein Video komplett zerstören.

---

## Rechte & Sichtbarkeit

- Dataset 1 zeigt mich selbst. Die Fotos liegen in [`dataset/Training 1/`](dataset/Training%201/), dazu generierte Testbilder von mir, beides mit meinem Einverständnis.
- Dataset 2 enthält neben eigenen Bildern auch Referenzbilder aus dem Web. Gezeigt werden nur die eigenen Bilder.
- Skizze, Animatic und alle Outputs sind eigene Arbeiten bzw. eigene KI-Generierungen. Die Leiterbahn-Textur wurde für das Projekt erzeugt. Die technischen Werte stammen aus den Metadaten der Original-Outputs. Die Bilder im Repo sind als JPG bzw. GIF exportiert und enthalten diese Metadaten nicht mehr.
- Nicht im Repo: die Referenzbilder aus dem Web und das Bewegungsvideo des menschlichen Auges, weil die Rechte bei Dritten liegen.
- Sichtbarkeit des Repos: öffentlich
