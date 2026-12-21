"""
Glitch Eye FX: einzelner ComfyUI Custom Node (keine Abhängigkeiten ausser numpy/torch, die ComfyUI schon hat).
Installation: diese Datei nach ComfyUI/custom_nodes/ kopieren und ComfyUI neu starten.
Node: "Glitch Eye FX" (Kategorie image/postprocessing).

Effekt: RGB-Split, horizontale Slice-Verschiebung (Displacement), Scanlines und Regenbogen-Glitch-Balken,
ungleichmässig verteilt über eine Rauschmaske. Mit Maske nur im maskierten Bereich; der Rand der Maske
löst sich in Slices und ausgefranste Pixel auf.
"""
import numpy as np
import torch


def _resize_nearest(a, h, w):
    ys = (np.arange(h) * a.shape[0] / h).astype(int)
    xs = (np.arange(w) * a.shape[1] / w).astype(int)
    return a[ys][:, xs]


def _resize_bilinear(a, h, w):
    gh, gw = a.shape
    y = np.linspace(0, gh - 1, h)
    x = np.linspace(0, gw - 1, w)
    y0 = np.floor(y).astype(int); x0 = np.floor(x).astype(int)
    y1 = np.minimum(y0 + 1, gh - 1); x1 = np.minimum(x0 + 1, gw - 1)
    wy = (y - y0)[:, None]; wx = (x - x0)[None, :]
    top = a[y0][:, x0] * (1 - wx) + a[y0][:, x1] * wx
    bot = a[y1][:, x0] * (1 - wx) + a[y1][:, x1] * wx
    return top * (1 - wy) + bot * wy


def _dilate(m, r):
    if r <= 0:
        return m.copy()
    # separable max filter (box), schnell genug fuer 1-4 MP
    k = int(r)
    pad = np.pad(m, ((0, 0), (k, k)), mode="edge")
    tmp = np.max(np.stack([pad[:, i:i + m.shape[1]] for i in range(0, 2 * k + 1, max(1, k // 8))]), axis=0)
    pad = np.pad(tmp, ((k, k), (0, 0)), mode="edge")
    out = np.max(np.stack([pad[i:i + m.shape[0]] for i in range(0, 2 * k + 1, max(1, k // 8))]), axis=0)
    return out


def _hsv_to_rgb(h):
    h6 = (h % 1.0) * 6.0
    c = np.array([abs(h6 - 3) - 1, 2 - abs(h6 - 2), 2 - abs(h6 - 4)])
    return np.clip(c, 0, 1)


def glitch(img, mask, seed, rgb_split, slice_count, slice_max_shift, scanline_strength,
           scanline_spacing, rainbow_bars, noise_scale, coverage, rim_width, rim_dissolve):
    rng = np.random.default_rng(seed)
    H, W, _ = img.shape
    m = np.ones((H, W), np.float32) if mask is None else mask.astype(np.float32)
    ring = np.clip(_dilate(m, rim_width) - m, 0, 1)
    region = np.clip(m + ring, 0, 1)

    # ungleichmaessige Rauschmaske (grob + fein)
    gh = max(2, int(H / max(4, noise_scale))); gw = max(2, int(W / max(4, noise_scale)))
    n = _resize_bilinear(rng.random((gh, gw)), H, W) * 0.7 + _resize_bilinear(rng.random((gh * 4, gw * 4)), H, W) * 0.3
    soft = np.clip((n - (1 - coverage)) / 0.15, 0, 1)
    G = np.clip(m * soft + ring * (0.6 + 0.4 * soft), 0, 1)

    out = img.copy()
    # RGB-Split
    if rgb_split > 0:
        s = int(rgb_split)
        split = img.copy()
        split[..., 0] = np.roll(img[..., 0], s, axis=1)
        split[..., 2] = np.roll(img[..., 2], -s, axis=1)
        split[..., 1] = np.roll(img[..., 1], s // 2, axis=0)
        out = out * (1 - G[..., None]) + split * G[..., None]

    # Slices / Displacement
    for _ in range(int(slice_count)):
        h = int(rng.integers(2, max(3, H // 25)))
        y = int(rng.integers(0, max(1, H - h)))
        band_g = G[y:y + h].mean(axis=1, keepdims=True)
        if band_g.max() < 0.05:
            continue
        shift = int(rng.integers(-slice_max_shift, slice_max_shift + 1))
        moved = np.roll(out[y:y + h], shift, axis=1)
        w = G[y:y + h][..., None]
        out[y:y + h] = out[y:y + h] * (1 - w) + moved * w

    # Regenbogen-Glitch-Balken
    for _ in range(int(rainbow_bars)):
        h = int(rng.integers(1, max(2, H // 120)))
        y = int(rng.integers(0, max(1, H - h)))
        x0 = int(rng.integers(0, W)); length = int(rng.integers(W // 20, W // 3 + 1))
        col = _hsv_to_rgb(rng.random())
        seg = np.zeros((h, W), np.float32)
        seg[:, x0:min(W, x0 + length)] = 1
        w = (seg * G[y:y + h])[..., None] * 0.75
        out[y:y + h] = out[y:y + h] * (1 - w) + col[None, None, :] * w

    # Scanlines
    if scanline_strength > 0 and scanline_spacing > 0:
        lines = (np.arange(H) % int(scanline_spacing) == 0).astype(np.float32)[:, None]
        out = out * (1 - (lines * region * scanline_strength)[..., None])

    # Rand ausfransen: Pixel im Ring zufaellig ausblenden / versetzen
    if rim_dissolve > 0:
        drop = (rng.random((H, W)) < ring * rim_dissolve * soft).astype(np.float32)
        out = out * (1 - drop[..., None])

    return np.clip(out, 0, 1).astype(np.float32)


class GlitchEyeFX:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "image": ("IMAGE",),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xFFFFFFFF, "control_after_generate": True}),
                "rgb_split": ("INT", {"default": 8, "min": 0, "max": 100}),
                "slice_count": ("INT", {"default": 60, "min": 0, "max": 500}),
                "slice_max_shift": ("INT", {"default": 60, "min": 0, "max": 1000}),
                "scanline_strength": ("FLOAT", {"default": 0.35, "min": 0.0, "max": 1.0, "step": 0.05}),
                "scanline_spacing": ("INT", {"default": 3, "min": 1, "max": 32}),
                "rainbow_bars": ("INT", {"default": 25, "min": 0, "max": 300}),
                "noise_scale": ("INT", {"default": 48, "min": 4, "max": 512}),
                "coverage": ("FLOAT", {"default": 0.55, "min": 0.0, "max": 1.0, "step": 0.05}),
                "rim_width": ("INT", {"default": 40, "min": 0, "max": 400}),
                "rim_dissolve": ("FLOAT", {"default": 0.5, "min": 0.0, "max": 1.0, "step": 0.05}),
            },
            "optional": {"mask": ("MASK",)},
        }

    RETURN_TYPES = ("IMAGE",)
    FUNCTION = "apply"
    CATEGORY = "image/postprocessing"

    def apply(self, image, seed, rgb_split, slice_count, slice_max_shift, scanline_strength,
              scanline_spacing, rainbow_bars, noise_scale, coverage, rim_width, rim_dissolve, mask=None):
        imgs = image.cpu().numpy().astype(np.float32)
        outs = []
        for i in range(imgs.shape[0]):
            img = imgs[i][..., :3]
            mk = None
            if mask is not None:
                mm = mask.cpu().numpy()
                mm = mm[min(i, mm.shape[0] - 1)] if mm.ndim == 3 else mm
                mk = _resize_nearest(mm, img.shape[0], img.shape[1]) if mm.shape != img.shape[:2] else mm
            outs.append(glitch(img, mk, seed + i, rgb_split, slice_count, slice_max_shift, scanline_strength,
                               scanline_spacing, rainbow_bars, noise_scale, coverage, rim_width, rim_dissolve))
        return (torch.from_numpy(np.stack(outs)).to(image.dtype),)


NODE_CLASS_MAPPINGS = {"GlitchEyeFX": GlitchEyeFX}
NODE_DISPLAY_NAME_MAPPINGS = {"GlitchEyeFX": "Glitch Eye FX"}
