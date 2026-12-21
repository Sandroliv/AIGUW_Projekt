# Workflows

Hier liegen nur die Workflows, die im Prozess eine Rolle spielen (siehe Abschnitt 4 im [README](../README.md)). Alle `.json`-Workflows laufen mit Core-Nodes, also ohne Custom Nodes. Laden: `.json` per Drag-and-drop in ComfyUI ziehen.

| Datei | Modelle | Wofür |
|---|---|---|
| `05_skizze_feuerauge_glitch.json` | FLUX.2 Klein 4B, Z-Image Turbo | Skizze → Feuer-Auge in drei Stufen |
| `custom_node/glitch_eye_fx.py` | – | Eigener Glitch-Node (Python). Funktioniert nur, wenn die Datei auf dem Server in `ComfyUI/custom_nodes/` liegt, deshalb auf dem HSLU-Server nicht nutzbar |
| `12_step_by_step_ki.json` | FLUX.2 Klein 4B | ⭐ Hauptworkflow fürs Bild, fünf KI-Steps in einem Run |
| `13_allgemein_ki.json` | FLUX.2 Klein 4B (+ eigene LoRA) | Prinzip von 12 für jedes Motiv, mit LoRA-Slot |
| `17_auge_blinzeln.json` | Wan 2.2 I2V 14B fp8 | Auge im Raum blinzeln lassen (Ergebnis: blinzelnde Pupille) |
| `leiterbahn_textur.png` | – | Eigene Linientextur als Alternative zur Web-Referenz in Step 3 |

## Benötigte Modelle

| Modell | Dateien |
|---|---|
| FLUX.2 Klein 4B | `flux-2-klein-4b`, `qwen_3_4b` (Text-Encoder), `flux2-vae` |
| Z-Image Turbo | `z_image_turbo_bf16`, `qwen_3_4b`, `ae` |
| Wan 2.2 I2V 14B | `wan2.2_i2v_high_noise_14B_fp8_scaled`, `wan2.2_i2v_low_noise_14B_fp8_scaled`, `umt5_xxl_fp8`, `wan_2.1_vae` |

## 05 · Skizze → Feuer-Auge

1. **Stufe 1 (FLUX.2 Klein):** Skizze als Bild 1 laden, Run. Ergebnis: Raum, Figur, sauberes Feuer-Auge mit grüner Schlitzpupille.
2. **Stufe 2 (Z-Image Inpaint):** Ergebnis aus Stufe 1 laden, Auge im MaskEditor übermalen. denoise 0.7, Maske +32 px. Raum und Figur bleiben pixelgleich.
3. **Stufe 3:** optional 2× Upscale (lanczos, ohne Modell).

Beim Öffnen ist nur Stufe 1 aktiv.

## 12 · Step by Step mit KI

| Step | Bild 2 | Bild 3 | Ergebnis |
|---|---|---|---|
| 1 | optional Stil-Referenz | optional | Skizze → Feuer-Auge |
| 2 | warmer Nebel | Lichtstrahl | Nebel und Licht um das Auge |
| 3 | Linien-Textur (z. B. `leiterbahn_textur.png`) | Dither-Korn | Linien und Korn nur am Rand |
| 4 | – | – | Licht und Farben harmonisieren |
| 5 | – | – | 2× Upscale + Detail-Pass (denoise 0.3) |

- **Referenzen an/aus:** Gruppentitel anklicken + **Ctrl+M** (grau = aus). Leere Bild-Nodes in aktiven Gruppen führen zu „Missing Inputs“.
- **Schalter links:** jeden Step einzeln an/aus.
- **Pupillenschutz:** Pupille und Iris werden aus Step 1 automatisch erkannt (Grün minus Rot, Standard 90 px) und bleiben in Step 2 und 3 pixelgleich.
- **Varianten:** Batch Count im Run-Menü erhöhen, gute Stufen mit Seed „fixed“ festhalten. Kein Latent-Batch grösser als 1 (Fehler auf dem Server).
- Die Datei enthält meine eigenen Einstellungen (4 Steps, cfg 1, 1 Megapixel, Wärme 1, Glow 1, Kontrast 0.1, Schärfe 0.3).

## 13 · Allgemein mit LoRA-Slot

Gleiches Prinzip wie 12, aber mit Prompt-Feld für jedes Motiv. Die eigene LoRA hängt im Node „LoRA aus Ostris AI Toolkit“ (Ctrl+B = an), Stärke 0.6 bis 1.0, Trigger-Wort ins Feld darüber. Die LoRA muss auf **FLUX.2 Klein 4B** trainiert sein, siehe [`../training/`](../training/).

## 17 · Blinzeln

Einstellungen, die auf dem Server funktionieren: 20 Steps, Wechsel high → low noise bei Step 10, cfg 3.5, shift 5, **keine Speed-LoRAs**. 832×432, 81 Frames, Bildrate vom Bewegungsvideo (ca. 24 fps).

Referenzbild laden und das Auge maskieren, Bewegungsvideo eines blinzelnden Auges laden, VIDEO-TREUE einstellen (Standard 5; zu ruhig → 6, zu menschlich → 4).

Das Bewegungsvideo ist nicht im Repo (Rechte bei Dritten). Jedes kurze Video eines blinzelnden Auges in Nahaufnahme funktioniert.

## Glitch-Node (Python)

`custom_node/glitch_eye_fx.py` ist ein einzelner ComfyUI-Node („Glitch Eye FX“, Kategorie image/postprocessing): RGB-Split, verschobene Bildstreifen, Scanlines und Regenbogen-Balken, mit Maske nur am Rand des Auges. Installation: Datei nach `ComfyUI/custom_nodes/` kopieren und ComfyUI neu starten. Auf einem Server ohne Dateizugriff geht das nicht, siehe Kapitel 4 im README.
