#!/usr/bin/env python3
"""Lorikeet brand ground (gradient) generator.

Recipe: soft colour fields of palette-limited ground hues (tints of the five brand primaries), mixed by
normalised Gaussian weights (a mesh gradient), a gentle domain warp for organic edges, an 18px blur
(at 1080px reference width) and 16% monochrome grain blended in overlay mode.

Outputs PNG (the reference render), SVG and CSS versions of the same ground.

Usage:
  python3 make_gradient.py --preset spectrum --size 1600x900 --out out/spectrum
  python3 make_gradient.py --hues blue,pink --size 1080x1080 --angle 135 --out out/blue-pink
  python3 make_gradient.py --list
Writes <out>.png, <out>.svg and <out>.css. Needs numpy and Pillow.
"""
import argparse, json, math, os, sys

# Ground hues: sampled from the real spectrum grounds (reports hero-spectrum.jpg / cta-spectrum.jpg and the
# product-page Rive grounds). Each is a tint of a brand primary. These are the only colours a ground may use.
HUES = {
    "blue":       ("#6A6DE1", "tint of Blue #4348DC"),
    "periwinkle": ("#8C8AE6", "lighter tint of Blue #4348DC"),
    "violet":     ("#A374E4", "Blue #4348DC and Pink #FF29E5 mixed"),
    "pink":       ("#E674E6", "tint of Pink #FF29E5"),
    "magenta":    ("#D940BA", "shade of Pink #FF29E5, warm grounds only"),
    "rose":       ("#F36B8E", "Pink #FF29E5 and Red #EA4921 mixed"),
    "orange":     ("#F37A47", "tint of Red #EA4921"),
    "red":        ("#EA5135", "tint of Red #EA4921"),
    "yellow":     ("#F2D356", "tint of Yellow #FACB12"),
    "mint":       ("#D0E6D0", "tint of Green #30B53D"),
}

# Presets fitted to the source grounds (x, y in 0..1 of the frame, r = blob reach as a share of the diagonal).
PRESETS = {
    # hero-spectrum.jpg (reports, wide): yellow and orange left, pink top right, blue bottom right
    "spectrum": [("yellow", .04, .10, .16), ("orange", .06, .92, .18), ("orange", .22, .70, .10), ("pink", .62, .05, .18),
                 ("pink", .92, .08, .16), ("periwinkle", .45, .80, .12), ("violet", .78, .55, .10), ("blue", .98, .98, .16)],
    # cta-spectrum.jpg (reports, warm): orange top left, pink top right, red bottom left, magenta bottom right
    "warm": [("orange", .08, .10, .34), ("pink", .95, .08, .30), ("rose", .55, .45, .22), ("red", .08, .95, .34),
             ("magenta", .80, .95, .26)],
    # Rive ground "violet" (ai-agents, credit unions)
    "violet": [("blue", .10, .05, .34), ("periwinkle", .70, .10, .26), ("violet", .30, .60, .22), ("pink", .10, .98, .34),
               ("pink", .65, .92, .26)],
    # Rive ground "sunset" (how-it-works)
    "sunset": [("pink", .02, .02, .22), ("periwinkle", .85, .02, .24), ("periwinkle", .50, .15, .14), ("yellow", .05, .70, .28),
               ("yellow", .40, .98, .18), ("orange", .98, .92, .24)],
    # Rive ground "mint" (industry tiles)
    "mint": [("blue", .02, .60, .30), ("periwinkle", .20, .05, .14), ("mint", .45, .45, .20), ("mint", .48, .95, .16),
             ("yellow", .95, .50, .34)],
    # blue to pink, the most common two-hue ground
    "blue-pink": [("blue", .05, .05, .36), ("periwinkle", .55, .25, .22), ("violet", .40, .70, .22), ("pink", .95, .95, .38)],
}

# palette ground hue that sits between two others, used where they meet (--hues)
MIDS = {frozenset(("blue", "pink")): "violet", frozenset(("periwinkle", "pink")): "violet", frozenset(("orange", "pink")): "rose",
        frozenset(("red", "pink")): "rose", frozenset(("blue", "violet")): "periwinkle", frozenset(("orange", "magenta")): "rose"}

BLUR_PX_AT_1080 = 18
SOFTEN = 0.08
GRAIN_OPACITY = 0.16
NOISE_SD = 0.105


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def blobs_from_hues(names, angle):
    """Spread 2-4 hues along a line at `angle` degrees, CSS convention (90 = left to right, 180 = top to bottom,
    135 = top left to bottom right), with an
    in-between tint where two neighbours meet. Gives a reproducible ground from a hue list."""
    if not 1 <= len(names) <= 4:
        raise SystemExit("pick 1 to 4 hues")
    for n in names:
        if n not in HUES:
            raise SystemExit(f"unknown hue {n}; choose from {', '.join(HUES)}")
    a = math.radians(angle)
    dx, dy = math.sin(a), -math.cos(a)  # CSS linear-gradient angle on a y-down canvas
    out = []
    k = len(names)
    for i, n in enumerate(names):
        t = 0.5 if k == 1 else i / (k - 1)
        s = t - 0.5
        x, y = 0.5 + s * dx * 1.05, 0.5 + s * dy * 1.05
        # off-axis second blob of the same hue keeps it from reading as a straight linear gradient
        ox, oy = -dy * 0.32, dx * 0.32
        out.append((n, x + ox * (1 if i % 2 else -1), y + oy * (1 if i % 2 else -1), 0.34))
        out.append((n, x - ox * 0.4, y - oy * 0.4, 0.24))
        if i:  # in-between tint where two neighbours meet (a palette ground hue), so the hues melt instead of splitting
            p = names[i - 1]; ts = (i - 0.5) / (k - 1) - 0.5; mx, my = 0.5 + ts * dx * 1.05, 0.5 + ts * dy * 1.05
            mid = MIDS.get(frozenset((p, n)))
            if mid: out.append((mid, mx, my, 0.30))
            else: out += [(p, mx, my, 0.22), (n, mx, my, 0.22)]
    return out


def field(blobs, W, H, warp=0.05, seed=7):
    warp = warp * min(1.0, H / W) if W > H else warp
    import numpy as np
    s = 320 / max(W, H)
    w, h = max(8, int(W * s)), max(8, int(H * s))
    ys, xs = np.mgrid[0:h, 0:w].astype(float)
    xs /= (w - 1); ys /= (h - 1)
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 2 * math.pi, 4)
    xw = xs + warp * np.sin(2 * math.pi * (1.1 * ys + 0.3 * xs) + ph[0]) + 0.5 * warp * np.sin(2 * math.pi * 2.3 * ys + ph[1])
    yw = ys + warp * np.cos(2 * math.pi * (0.9 * xs + 0.2 * ys) + ph[2]) + 0.5 * warp * np.cos(2 * math.pi * 2.1 * xs + ph[3])
    asp = W / H
    diag = math.hypot(asp, 1)
    acc = np.zeros((h, w, 3)); wsum = np.zeros((h, w))
    for name, bx, by, r in blobs:
        c = np.array(hex_rgb(HUES[name][0]), float)
        d2 = ((xw - bx) * asp) ** 2 + (yw - by) ** 2
        wt = np.exp(-d2 / (2 * (r * diag * 0.5) ** 2))
        acc += wt[..., None] * c; wsum += wt
    out = acc / np.maximum(wsum, 1e-9)[..., None]
    # soften: a wide blur on the field itself (8% of the short side), so hues melt rather than meet at an edge
    sig = SOFTEN * (w + h) / 2
    k = np.arange(-int(3 * sig), int(3 * sig) + 1)
    g = np.exp(-k ** 2 / (2 * sig ** 2)); g /= g.sum(); p = len(k) // 2
    pad = np.pad(out, ((p, p), (p, p), (0, 0)), mode="edge")
    pad = np.apply_along_axis(lambda v: np.convolve(v, g, "valid"), 0, pad)
    return np.apply_along_axis(lambda v: np.convolve(v, g, "valid"), 1, pad)


def render_png(blobs, W, H, path, grain=GRAIN_OPACITY, seed=7):
    import numpy as np
    from PIL import Image, ImageFilter
    f = field(blobs, W, H, seed=seed)
    im = Image.fromarray(np.clip(f, 0, 255).astype("uint8")).resize((W, H), Image.BICUBIC)
    im = im.filter(ImageFilter.GaussianBlur(BLUR_PX_AT_1080 * W / 1080))
    b = np.asarray(im).astype(float) / 255
    # grain: monochrome noise made at half resolution (one grain = 2 output px, like the 2x social renders) with the
    # same contrast as templates/lib/grounds.py, overlay-blended at 16%; measured to match the reference social cards
    rng = np.random.default_rng(seed + 1)
    n0 = np.clip(0.5 + rng.normal(0, NOISE_SD, (max(1, H // 2), max(1, W // 2))), 0, 1)
    n = np.asarray(Image.fromarray((n0 * 255).astype("uint8")).resize((W, H), Image.BILINEAR)).astype(float)[..., None] / 255
    ov = np.where(b < 0.5, 2 * b * n, 1 - 2 * (1 - b) * (1 - n))
    out = b * (1 - grain) + ov * grain
    Image.fromarray((np.clip(out, 0, 1) * 255).astype("uint8")).save(path)


def base_hex(blobs):
    return HUES[max(blobs, key=lambda b: b[3])[0]][0]


def css(blobs, W, H, cls="lk-ground"):
    layers = []
    diag = math.hypot(W, H)
    for name, x, y, r in reversed(blobs):
        hx = HUES[name][0]
        rad = round(r * diag * 2.0)
        layers.append(f"radial-gradient({rad}px circle at {x * 100:.0f}% {y * 100:.0f}%, {hx} 0%, {hx}00 100%)")
    first = base_hex(blobs)  # palette hue with the widest reach, so the CSS/SVG stay palette-only
    grain = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'>"
             "<filter id='g'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/>"
             "<feColorMatrix type='saturate' values='0'/></filter><rect width='240' height='240' filter='url(%23g)'/></svg>\")")
    return (f"/* Lorikeet ground: {', '.join(n for n, *_ in blobs)} ({W}x{H}). Generated by make_gradient.py. */\n"
            f".{cls}{{position:relative;overflow:hidden;background:{first}}}\n"
            f".{cls}::before{{content:\"\";position:absolute;inset:-60px;filter:blur({BLUR_PX_AT_1080}px);background-color:{first};\n  background-image:\n    "
            + ",\n    ".join(layers) + "}\n"
            f".{cls}::after{{content:\"\";position:absolute;inset:0;opacity:{GRAIN_OPACITY};mix-blend-mode:overlay;background:{grain}}}\n"
            f".{cls}>*{{position:relative;z-index:1}}\n")


def svg(blobs, W, H):
    diag = math.hypot(W, H)
    defs, shapes = [], []
    for i, (name, x, y, r) in enumerate(blobs):
        hx = HUES[name][0]
        defs.append(f'<radialGradient id="b{i}"><stop offset="0" stop-color="{hx}"/><stop offset="1" stop-color="{hx}" stop-opacity="0"/></radialGradient>')
        shapes.append(f'<circle cx="{x * W:.0f}" cy="{y * H:.0f}" r="{r * diag * 2.0:.0f}" fill="url(#b{i})"/>')
    first = base_hex(blobs)  # palette hue with the widest reach, so the CSS/SVG stay palette-only
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<defs>{"".join(defs)}<filter id="blur" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="{BLUR_PX_AT_1080 * W / 1080:.1f}"/></filter>'
            f'<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter>'
            f'<clipPath id="c"><rect width="{W}" height="{H}"/></clipPath></defs>'
            f'<g clip-path="url(#c)"><g filter="url(#blur)"><rect x="-60" y="-60" width="{W + 120}" height="{H + 120}" fill="{first}"/>{"".join(reversed(shapes))}</g>'
            f'<rect width="{W}" height="{H}" filter="url(#grain)" opacity="{GRAIN_OPACITY}" style="mix-blend-mode:overlay"/></g></svg>')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS))
    ap.add_argument("--hues", help="comma list of 1-4 ground hues, e.g. blue,pink")
    ap.add_argument("--angle", type=float, default=135, help="direction the hues run, degrees, as in CSS linear-gradient (135 = top left to bottom right; with --hues)")
    ap.add_argument("--size", default="1080x1080", help="WxH in px, e.g. 1080x1080, 1080x1350, 1920x1080")
    ap.add_argument("--grain", type=float, default=GRAIN_OPACITY)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--out", help="output path without extension")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    if a.list:
        print(json.dumps({"hues": {k: v[0] for k, v in HUES.items()}, "presets": list(PRESETS)}, indent=1)); return
    if not a.out or not (a.preset or a.hues):
        ap.error("--out and one of --preset / --hues are required")
    W, H = (int(v) for v in a.size.lower().split("x"))
    blobs = PRESETS[a.preset] if a.preset else blobs_from_hues([h.strip() for h in a.hues.split(",")], a.angle)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    render_png(blobs, W, H, a.out + ".png", a.grain, a.seed)
    open(a.out + ".svg", "w").write(svg(blobs, W, H))
    open(a.out + ".css", "w").write(css(blobs, W, H))
    print(f"wrote {a.out}.png/.svg/.css ({W}x{H})")


if __name__ == "__main__":
    main()
