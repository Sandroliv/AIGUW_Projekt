# [Projekttitel]

> **Vorlage AIGUW – Dein Stil, dein Bildmodell (HSLU)**
> Ersetze alles in [eckigen Klammern] und lösche die Hinweise in den `>`-Blöcken vor der Abgabe.
> Ziel: Jemand, der nicht im Kurs war, kann deinen Weg vom Dataset zum Bildmodell nachvollziehen – inklusive der Umwege.

**Name:** [Vorname Nachname]  
**Modul:** AIGUW · HSLU · [Semester]  
**Modell-Typ:** LoRA auf [Basismodell, z. B. SDXL / Flux / …]

![Titelbild: dein bestes Resultat](outputs/titelbild.png)

---

## 1. Idee & Kontext

> 3–5 Sätze. Was soll dein Modell können? Für welches Medium bzw. welchen Kontext (Game, UX, Web, …)? Warum gerade dieser Stil / dieses Konzept?

[Text]

---

## 2. Dataset

> Was hast du gesammelt, woher stammt es, und wie hast du es aufbereitet?

| | |
|---|---|
| Anzahl Bilder | [z. B. 32] |
| Quelle | [eigene Fotos / eigene Zeichnungen / …] |
| Auflösung / Format | [z. B. 1024×1024, zugeschnitten] |
| Trigger-Wort | [z. B. `mystyle`] |

**Auszug aus dem Dataset:**

![Dataset-Auszug](dataset/uebersicht.png)

**Captioning:** [Wie hast du die Bilder beschrieben – manuell, automatisch, gemischt? Ein bis zwei Beispiel-Captions.]

```text
[Beispiel-Caption]
```

**Kuratierung:** [Was hast du aussortiert und warum? Was macht dein Dataset konsistent?]

---

## 3. Training

> Die wichtigsten Einstellungen – kein vollständiger Config-Dump nötig. Die Config-Datei kannst du unter `training/` ablegen.

| Parameter | Wert |
|---|---|
| Basismodell | [ ] |
| Tool | [z. B. AI-Toolkit, Kohya, …] |
| Steps / Epochen | [ ] |
| Learning Rate | [ ] |
| Rank / Alpha | [ ] |
| Trainingsdauer | [ ] |

**Verlauf:** Testbilder über die Epochen hinweg

![Testbilder pro Epoche](training/epochen-vergleich.png)

---

## 4. Iterationen

> Der wichtigste Teil. Was hat nicht funktioniert, was hast du daraufhin geändert, und was hat es gebracht?

### Versuch 1
- **Setup:** [ ]
- **Beobachtung:** [ ]
- **Änderung für den nächsten Versuch:** [ ]

### Versuch 2
- **Setup:** [ ]
- **Beobachtung:** [ ]
- **Änderung für den nächsten Versuch:** [ ]

[… weitere Versuche nach Bedarf]

---

## 5. Resultate & Workflow

**Ausgewählte Outputs:**

![Resultat 1](outputs/resultat-1.png)
![Resultat 2](outputs/resultat-2.png)

**ComfyUI-Workflow:** [`workflows/workflow.json`](workflows/workflow.json)

![Screenshot des Workflows](workflows/workflow.png)

[Kurz: Wie ist der Workflow aufgebaut? Welche Prompts, Gewichtung des LoRA, besondere Nodes?]

**Modell-Datei:** [Link zum LoRA, z. B. Hugging Face oder SWITCHdrive]

> Die `.safetensors`-Datei gehört **nicht** ins Repo (GitHub blockt Dateien über 100 MB) – stattdessen hier verlinken.

---

## 6. Learnings

> 3–5 Punkte. Was würdest du beim nächsten Mal anders machen? Was hat dich überrascht?

- [ ]
- [ ]
- [ ]

---

## Rechte & Sichtbarkeit

> Das Repo ist **öffentlich**. Privat nur in begründeten Ausnahmen – nach Absprache mit den Dozierenden; dann lädst du sie als Collaborators ein.
> Begründete Ausnahmen sind z. B.: erkennbare Personen ohne Einverständnis zur Veröffentlichung, Material Dritter, Auftrags- oder NDA-Arbeiten.
> Alternativ: Repo öffentlich lassen und nur einen unkritischen Auszug des Datasets zeigen.

- Bildrechte am Dataset: [eigene Bilder / mit Einverständnis von … / …]
- Sichtbarkeit des Repos: [öffentlich / privat, weil …]
