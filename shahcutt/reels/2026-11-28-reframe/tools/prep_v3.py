#!/usr/bin/env python3
"""The paper texture for v3's light B-roll pages (the reference's collage and type slides).

usage: python3 tools/prep_v3.py      -> assets/img/paper.png (600x1066, cream with soft stains and grain)
"""
import os
import numpy as np
from PIL import Image

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img")
rng = np.random.default_rng(29)


def noise(w, h, cells):
    """smooth value noise: a small random grid upsampled bicubically"""
    g = (rng.random((cells[1], cells[0])) * 255).astype(np.uint8)
    return np.asarray(Image.fromarray(g).resize((w, h), Image.BICUBIC)).astype(np.float32) / 255.0


def fractal(w, h, base=4, octaves=5):
    out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        c = base * 2 ** o; out += amp * noise(w, h, (c, max(2, round(c * h / w)))); tot += amp; amp *= 0.55
    return out / tot


def main():
    W, H = 600, 1066
    stains = np.clip((fractal(W, H, 3, 6) - 0.5) * 2.2, -1, 1)
    grain = rng.normal(0, 1, (H, W)).astype(np.float32)
    base = np.array([0.925, 0.905, 0.862], np.float32)
    p = base[None, None] * (1 + 0.045 * stains[..., None]) + 0.018 * grain[..., None]
    Image.fromarray((np.clip(p, 0, 1) * 255 + 0.5).astype(np.uint8)).save(os.path.join(D, "paper.png"), optimize=True)
    print("wrote paper.png")


if __name__ == "__main__":
    main()
