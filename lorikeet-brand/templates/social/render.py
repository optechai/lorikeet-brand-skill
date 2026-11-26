#!/usr/bin/env python3
"""Lorikeet social cards (ported from lorikeet-reports shared/social/render.py, the approved Ghosted card system).

  python3 render.py spec.json outdir/ [--fallback-fonts] [--fontdir DIR] [--scale 2]

spec.json: {"source": "where the figures come from (kept in the spec for checking, never printed on the image)", "ground": "spectrum",
            "cards": [{"name": "...", "type": "stat|quote|chart|compare|bento", "format": "1:1|4:5|16:9", ...}]}
Card fields: stat {number, text, sub?}; quote {quote, who, size?}; chart {title, rows: [[label, value, highlight?]]};
compare {title, items: [{number, text}, {number, text}], note?} (note only for small bases: "Directional: bases N and N."); bento {items: 4 x {number, text}}.
ground (spec or card): spectrum | warm | violet | sunset | prism | orchid | mint | amber (published files),
or "preset:<name>" / "hues:blue,pink" to render a new ground with ../gradient/make_gradient.py.
No source line, URL, hashtag, date stamp or "New report" label is drawn on the image (put the source in the post text).
Refuses: em or en dashes, figures without a source in the spec. Writes <name>.png (2x) and gallery.html.
"""
import argparse, html, json, os, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "lib")); sys.path.insert(0, str(HERE.parent / "gradient"))
import render as R  # noqa: E402
import make_gradient as MG  # noqa: E402

ASSETS = HERE.parent.parent / "assets"
SIZES = {"1:1": (1080, 1080), "4:5": (1080, 1350), "16:9": (1600, 900)}
FILES = {"spectrum": "lorikeet-spectrum-hero.jpg", "warm": "lorikeet-spectrum-cta.jpg", "violet": "lorikeet-gradient-violet.jpg", "sunset": "lorikeet-gradient-sunset.jpg",
         "prism": "lorikeet-gradient-prism.jpg", "orchid": "lorikeet-gradient-orchid.jpg", "mint": "lorikeet-gradient-mint.jpg", "amber": "lorikeet-gradient-amber.jpg"}
sys.path.insert(0, str(HERE.parent / "lib"))
from smartquotes import smart  # noqa: E402
esc = lambda t: html.escape(smart(str(t)), quote=False)

CSS = """
:root{--serif:'PP Cirka','LK Lining Figures',Georgia,'Times New Roman',serif;--sans:'ABC Ginto','ABC Ginto Normal','Helvetica Neue',Helvetica,Arial,sans-serif}
/* Georgia has old-style figures; the fallback takes digits from Times New Roman (lining) so numbers sit level */
@font-face{font-family:'LK Lining Figures';src:local('Times New Roman'),local('TimesNewRomanPSMT'),local('Times');unicode-range:U+0030-0039}
html.fallback-fonts{--serif:'LK Lining Figures',Georgia,'Times New Roman',serif;--sans:'Helvetica Neue',Helvetica,Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:Wpx;height:Hpx;overflow:hidden}
body{position:relative;font-family:var(--sans);color:#1A1A1A;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:-60px;background-size:cover;filter:blur(18px)}
.grain{position:absolute;inset:0;opacity:.16;mix-blend-mode:overlay}
.f{position:absolute;left:64px;right:64px;top:132px;bottom:64px;display:grid;gap:18px}
.logo{position:absolute;left:64px;top:56px;height:38px}
.note{position:absolute;left:64px;right:64px;bottom:22px;color:#FFFFFF;font-size:20px;line-height:1.3}
.c{background:#FFFFFF;border-radius:32px;padding:56px;display:flex;flex-direction:column;min-width:0;min-height:0}
.n{font-family:var(--serif);font-variant-numeric:lining-nums;color:#4348DC;line-height:.95;letter-spacing:-.02em;word-spacing:.09em}
.t{font-size:44px;line-height:1.22}
.k{font-size:28px;color:#666666;line-height:1.3}
.q{font-family:var(--serif);line-height:1.12;letter-spacing:-.01em;word-spacing:.09em}
h2{font-family:var(--serif);font-weight:400;font-size:54px;line-height:1.1;letter-spacing:-.01em;word-spacing:.09em}
.r{display:grid;grid-template-columns:1fr 110px;column-gap:18px;align-items:end}
.lb{font-size:28px;line-height:1.2;margin-bottom:10px}
.tr{grid-column:1/2;height:26px;border-radius:13px;background:#EFEFF2;overflow:hidden}
.b{height:100%;border-radius:13px;background:#C9CAD6}.hi .b{background:#4348DC}
.v{font-family:var(--serif);font-size:46px;line-height:1;text-align:right;grid-row:1/3;grid-column:2;align-self:end}
.hi .v{color:#4348DC}
.t,.q,h2,.ct{text-wrap:balance}
.ct{color:#FFFFFF;font-family:var(--serif);font-size:44px;line-height:1.1;letter-spacing:-.01em}
"""
GRAIN = ('<svg class="grain" width="W" height="H"><filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" '
         'stitchTiles="stitch"/><feColorMatrix type="saturate" values="0"/></filter><rect width="W" height="H" filter="url(#n)"/></svg>')


def body(g, W, H):
    t = g["type"]; wide = W > H; tall = H > W
    if t == "stat":
        sz = 300 if W == 1080 else 300
        if wide:
            return (f'<div class=f style="grid-template-rows:1fr"><div class=c style="flex-direction:row;align-items:center;gap:64px">'
                    f'<div class=n style="font-size:{sz}px;flex:0 0 auto">{esc(g["number"])}</div><div><div class=t style="font-size:60px">{esc(g["text"])}</div>'
                    + (f'<div class=k style="margin-top:18px">{esc(g["sub"])}</div>' if g.get("sub") else "") + "</div></div></div>")
        return (f'<div class=f style="grid-template-rows:1fr"><div class=c style="justify-content:space-between"><div class=n style="font-size:{sz}px">{esc(g["number"])}</div>'
                f'<div><div class=t style="font-size:{56 if tall else 50}px">{esc(g["text"])}</div>'
                + (f'<div class=k style="margin-top:22px">{esc(g["sub"])}</div>' if g.get("sub") else "") + "</div></div></div>")
    if t == "quote":
        size = g.get("size", 92 if wide else (104 if tall else 96))
        return (f'<div class=f style="grid-template-rows:1fr"><div class=c style="justify-content:space-between"><div class=q style="font-size:{size}px">{esc(g["quote"])}</div>'
                f'<div class=k>{esc(g["who"])}</div></div></div>')
    if t == "compare":
        a, b = g["items"]
        num = 190 if wide else 170
        card = lambda x, hi: (f'<div class=c style="justify-content:space-between;padding:48px"><div class=n style="font-size:{num}px;color:{"#4348DC" if hi else "#9A9BB0"}">{esc(x["number"])}</div>'
                              f'<div class=t style="font-size:{36 if wide else 38}px">{esc(x["text"])}</div></div>')
        grid = "grid-template-columns:1fr 1fr" if wide else "grid-template-rows:1fr 1fr"
        top = 210 if wide else 250
        return (f'<div class=ct style="position:absolute;left:64px;right:64px;top:126px;height:{top - 140}px;display:flex;align-items:flex-end;font-size:{44 if wide else 42}px">{esc(g["title"])}</div>'
                f'<div class=f style="top:{top}px;{grid}">{card(a, 1)}{card(b, 0)}</div>'
                + (f'<div class=note>{esc(g["note"])}</div>' if g.get("note") else ""))
    if t == "chart":
        mx = max(r[1] for r in g["rows"]) * 1.08; unit = g.get("unit", "%")
        rows = "".join(f'<div class="r{" hi" if (len(r) > 2 and r[2]) else ""}"><div class=lb>{esc(r[0])}</div><div class=v>{r[1]}{unit}</div>'
                       f'<div class=tr><div class=b style="width:{r[1] / mx * 100:.1f}%"></div></div></div>' for r in g["rows"])
        pad = "40px 56px" if wide else "56px"
        return f'<div class=f style="grid-template-rows:1fr"><div class=c style="justify-content:space-between;gap:{18 if wide else 26}px;padding:{pad}"><h2 style="font-size:{46 if wide else 54}px">{esc(g["title"])}</h2>{rows}</div></div>'
    if t == "bento":
        cols = "1fr 1fr"; rows = "1fr 1fr"
        num = 104 if wide else 120; ts = 30 if wide else 32
        cells = "".join(f'<div class=c style="padding:{32 if wide else 40}px;justify-content:space-between"><div class=n style="font-size:{num}px">{esc(x["number"])}</div>'
                        f'<div class=t style="font-size:{ts}px">{esc(x["text"])}</div></div>' for x in g["items"])
        return f'<div class=f style="grid-template-columns:{cols};grid-template-rows:{rows}">{cells}</div>'
    raise SystemExit(f"unknown card type {t}")


def ground_url(name, W, H, outdir):
    if name.startswith(("preset:", "hues:")):
        key = re.sub(r"[^a-z0-9]+", "-", name.lower())
        p = outdir / f"_ground-{key}-{W}x{H}.png"
        if not p.exists():
            blobs = MG.PRESETS[name[7:]] if name.startswith("preset:") else MG.blobs_from_hues(name[5:].split(","), 135)
            MG.render_png(blobs, W, H, str(p))
        return p.as_uri()
    return (ASSETS / "grounds" / FILES[name]).as_uri()


def check(spec):
    problems = []
    for g in spec["cards"]:
        blob = json.dumps(g, ensure_ascii=False)
        if "\u2014" in blob or "\u2013" in blob: problems.append(f"{g['name']}: em or en dash")
        if re.search(r"\d", blob.replace(g.get("format", ""), "")) and not (g.get("source") or spec.get("source")):
            problems.append(f"{g['name']}: has figures but no source line")
    if problems: sys.exit("REFUSED:\n  " + "\n  ".join(problems))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec"); ap.add_argument("out"); ap.add_argument("--fallback-fonts", action="store_true"); ap.add_argument("--fontdir")
    ap.add_argument("--scale", type=float, default=2)
    a = ap.parse_args()
    spec = json.loads(pathlib.Path(a.spec).read_text()); check(spec)
    out = pathlib.Path(a.out).resolve(); out.mkdir(parents=True, exist_ok=True)
    logo = (ASSETS / "logos/lorikeet-logo-white.svg").as_uri()
    done = []
    for g in spec["cards"]:
        W, H = SIZES[g["format"]]
        bg = ground_url(g.get("ground", spec.get("ground", "spectrum")), W, H, out)
        page = out / f"{g['name']}.html"
        fontcss = ""
        page.write_text("<!doctype html><meta charset=utf-8><meta name=\"brand-profile\" content=\"general\">"
                        f"<style>{CSS.replace('Wpx', f'{W}px').replace('Hpx', f'{H}px')}</style>"
                        + ("<script>document.documentElement.classList.add('fallback-fonts')</script>" if a.fallback_fonts else "")
                        + f"<div class=bg style=\"background-image:url('{bg}');background-position:{g.get('pos', 'center')}\"></div>{GRAIN.replace('W', str(W)).replace('H', str(H))}"
                        f"<img class=logo src='{logo}' alt='Lorikeet'>{body(g, W, H)}")
        ns = argparse.Namespace(html=str(page), out=str(out / f"{g['name']}.png"), w=W, h=H, scale=a.scale, query=None,
                                size=None, fallback_fonts=False, fontdir=a.fontdir)
        R.png(ns)
        if not os.environ.get("KEEP_HTML"): page.unlink()
        done.append((g, W, H))
    gal = "".join(f'<figure><img src="{g["name"]}.png" style="width:{min(420, 420 * W // H)}px"><figcaption>{esc(g["name"])}, {g["format"]}</figcaption></figure>' for g, W, H in done)
    (out / "gallery.html").write_text("<!doctype html><meta charset=utf-8><title>Lorikeet social cards</title><style>body{font:15px/1.4 Helvetica,Arial,sans-serif;background:#F2F2F3;margin:0;padding:32px;color:#1A1A1A}"
                                      "main{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start}figure{margin:0}img{display:block}figcaption{margin-top:8px;color:#555555}</style>"
                                      f"<main>{gal}</main>")
    print("gallery:", out / "gallery.html")


if __name__ == "__main__":
    main()
