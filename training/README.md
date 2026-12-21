# Training

## Training 1: LoRA von mir selbst (abgeschlossen)

- Ein erster Versuch, um das Training auszuprobieren. Ein Ziel hatte ich damals noch nicht.
- 30 eigene Fotos, Trigger-Wort `draifge456`, Basismodell Z-Image Turbo, 3000 Steps, Ostris AI Toolkit, NVIDIA-Blackwell-GPU über die Mediadock-Abteilung
- Testbilder zu fünf Prompts über drei Zwischenstände: [`epochen-vergleich.jpg`](epochen-vergleich.jpg)
- Ergebnis nicht zufriedenstellend. Am nächsten an mich kommt Step 2500, Sample 2, Seed 43: [`bestes-ergebnis.jpg`](bestes-ergebnis.jpg). Weitere gute Testbilder: [`testbilder-lora-ich.jpg`](testbilder-lora-ich.jpg)
- Verfluchte Ergebnisse (Bier, obwohl ich kein Bier trinke; kariertes Kleid): [`cursed.jpg`](cursed.jpg)

## Training 2: Feuer-Auge (abgeschlossen)

- Trigger-Wort `adfgadgsdfg`, kleines gemischtes Dataset (siehe [`../dataset/README.md`](../dataset/README.md)), 8 Bilder, Basismodell FLUX.1, 3000 Steps, Ostris AI Toolkit, NVIDIA-Blackwell-GPU über die Mediadock-Abteilung. Testbilder 1024×1024, LoRA-Stärke 1.0, Seeds 42–46
- Testbilder: [`testbilder-feuerauge.jpg`](testbilder-feuerauge.jpg). Feuer und grüne Pupille sitzen, aber der Look ist uneinheitlich.

## Nächster Durchgang (vorbereitet)

### Warum FLUX.2 Klein 4B

Alle Bild-Workflows (12 und 13) laufen auf FLUX.2 Klein 4B. Eine LoRA passt nur zum Modell, auf dem sie trainiert wurde. Trainiert wird deshalb auf **FLUX.2 Klein Base 4B** (`black-forest-labs/FLUX.2-klein-base-4B`), das das Ostris AI Toolkit unterstützt (Architektur `flux2_klein_4b`).

### Config

[`lora_feuerauge_flux2_klein_4b.yaml`](lora_feuerauge_flux2_klein_4b.yaml), aufgebaut nach dem Beispiel `train_lora_flux_24gb.yaml` aus dem [Ostris AI Toolkit](https://github.com/ostris/ai-toolkit):

| Parameter | Wert |
|---|---|
| Rank / Alpha | 16 / 16 |
| Learning Rate | 1e-4, Optimizer adamw8bit |
| Steps | 2000, Zwischenstand alle 250 Steps |
| Auflösung | 512, 768, 1024 (Buckets) |
| Trigger-Wort | `feuerauge` |

Vor dem Start den Pfad unter `folder_path` auf den Dataset-Ordner setzen.

### Ablauf (geplant)

1. Dataset nach [`../dataset/README.md`](../dataset/README.md) zusammenstellen und beschriften
2. Training im AI Toolkit starten (GUI oder CLI)
3. Die Testbilder alle 250 Steps vergleichen und den besten Zwischenstand wählen → `epochen-vergleich-feuerauge.png` hier ablegen
4. LoRA-Datei auf den ComfyUI-Server in den Ordner `loras` legen und in Workflow 13 testen (Stärke 0.6–1.0)
5. Die `.safetensors`-Datei **nicht** ins Repo laden, sondern im README verlinken

### Noch offen

- Trainingsdauer
- Vergleichsbild über die Zwischenstände (`epochen-vergleich-feuerauge.png`)
