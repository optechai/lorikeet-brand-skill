#!/usr/bin/env python3
"""Bake Lorikeet spectrum slide grounds: the real spectrum image, cover-cropped, blurred 18px (per CSS px) and finished
with 16% monochrome grain in overlay mode, all baked into the pixels so the grain survives PDF export.
Matches the social card system (lorikeet-reports shared/social/render.py) at the same pixel scale.

  python3 grounds.py ../../assets/grounds/lorikeet-spectrum-hero.jpg out.jpg [--size 1600x900] [--scale 2]
"""
import argparse
import numpy as np
from PIL import Image, ImageFilter

GRAIN_OPACITY = 0.16
NOISE_SD = 0.1  # fractal-noise contrast per CSS px, tuned so 2x output measures like the reference social cards


def cover(im, w, h):
    iw, ih = im.size; t = w / h
    if iw / ih > t:
        nw = int(ih * t); im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
    else:
        nh = int(iw / t); im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
    return im.resize((w, h), Image.LANCZOS)


def add_grain(im, css_w, css_h, opacity=GRAIN_OPACITY, sd=NOISE_SD, seed=11):
    """Overlay-blend monochrome noise generated at CSS-pixel scale and upsampled to the image size."""
    W, H = im.size
    rng = np.random.default_rng(seed)
    n = np.clip(0.5 + rng.normal(0, sd, (css_h, css_w)), 0, 1)
    n = np.asarray(Image.fromarray((n * 255).astype("uint8")).resize((W, H), Image.BILINEAR)).astype(float)[..., None] / 255
    b = np.asarray(im.convert("RGB")).astype(float) / 255
    ov = np.where(b < 0.5, 2 * b * n, 1 - 2 * (1 - b) * (1 - n))
    return Image.fromarray((np.clip(b * (1 - opacity) + ov * opacity, 0, 1) * 255).round().astype("uint8"))


def slide_ground(src, out, css_w=1600, css_h=900, scale=2, blur_css=18):
    W, H = css_w * scale, css_h * scale; m = 60 * scale
    im = cover(Image.open(src).convert("RGB"), W + 2 * m, H + 2 * m).filter(ImageFilter.GaussianBlur(blur_css * scale))
    im = im.crop((m, m, m + W, m + H))
    add_grain(im, css_w, css_h).save(out, quality=95, subsampling=0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("--size", default="1600x900"); ap.add_argument("--scale", type=int, default=2)
    a = ap.parse_args(); w, h = (int(v) for v in a.size.split("x"))
    slide_ground(a.src, a.out, w, h, a.scale)
