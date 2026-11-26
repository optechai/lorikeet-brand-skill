#!/usr/bin/env python3
"""Render Lorikeet brand templates with headless Chrome.

  python3 render.py pdf  <page.html> <out.pdf> [--size a4|a4-landscape|slide] [--bleed 3] [--fallback-fonts] [--fontdir DIR]
  (every PDF is A4; slides are 1600 x 900 HTML exported to PDF or PNG)
  python3 render.py png  <page.html> <out.png> --w 1080 --h 1080 [--scale 2] [--query "slide=3"] [--fallback-fonts] [--fontdir DIR]
  python3 render.py deck <deck.html> <outdir> [--scale 1]            # one 1600x900 PNG per slide
  python3 render.py fonts                                             # report which brand fonts this machine has
  python3 render.py init <template> <workdir>                         # self-contained working copy (see below)

init copies a template into your own folder with report.css and the kit assets beside it, paths rewritten, so the
source HTML renders from anywhere and can be handed over as a folder. Templates: one-pager, press-release, brochure,
bifold, deck, email. After rendering, the layout guard prints "LAYOUT WARNING" when content runs past a slide frame
or into a page footer; fix it before handing over.

Fonts: templates name 'PP Cirka' and 'ABC Ginto' first, then the fallbacks, so installed brand fonts are used
automatically. --fontdir points at a local folder of the licensed woff2/otf files (never bundled with the skill);
--fallback-fonts forces Georgia / Helvetica: preview for employees, and the route everyone outside Lorikeet always uses.
Browser: set CHROME=/path/to/chrome, otherwise Google Chrome, Chromium or a Playwright chromium is used.
"""
import argparse, glob, json, os, pathlib, re, shutil, subprocess, sys, tempfile, urllib.parse

SIZES = {"a4": ("A4", 794, 1123), "a4-landscape": ("A4 landscape", 1123, 794), "slide": ("1600px 900px", 1600, 900)}


def find_chrome():
    if os.environ.get("CHROME"): return os.environ["CHROME"]
    cands = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium"]
    cands += sorted(glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-mac-*/chrome-headless-shell")), reverse=True)
    cands += sorted(glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-linux*/*headless_shell")), reverse=True)
    for c in cands:
        if os.path.exists(c): return c
    for n in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        if shutil.which(n): return shutil.which(n)
    sys.exit("No Chrome found. Install Google Chrome or run: npx playwright install chromium, or set CHROME=")


def url_for(html, args, extra=None):
    q = {}
    if getattr(args, "size", None): q["size"] = args.size
    if getattr(args, "fallback_fonts", False): q["fonts"] = "fallback"
    if getattr(args, "fontdir", None): q["fontdir"] = pathlib.Path(args.fontdir).resolve().as_uri()
    if getattr(args, "bleed", None): q["bleed"] = str(args.bleed)
    if extra: q.update(extra)
    u = pathlib.Path(html).resolve().as_uri()
    return u + ("?" + urllib.parse.urlencode(q) if q else "")


def chrome(args_list):
    r = subprocess.run([find_chrome(), "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                        "--no-pdf-header-footer", "--run-all-compositor-stages-before-draw", "--virtual-time-budget=6000"] + args_list,
                       capture_output=True, text=True)
    return r


def pdf(a):
    out = pathlib.Path(a.out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists(): out.unlink()
    chrome([f"--print-to-pdf={out}", url_for(a.html, a)])
    if not out.exists() or out.stat().st_size == 0: sys.exit("Chrome did not write the PDF")
    pages = None
    try:
        from pypdf import PdfReader; pages = len(PdfReader(str(out)).pages)
    except Exception: pass
    print(f"wrote {out} ({out.stat().st_size // 1024} KB{', %d pages' % pages if pages else ''})")
    layout_check(a)


def layout_check(a):
    """Load the page once and print what the template's layout guard found (content past a slide frame or into a page footer)."""
    w, h = (1600, 900) if getattr(a, "size", None) == "slide" or a.cmd == "deck" else (1240, 1754)
    r = chrome([f"--window-size={w},{h}", "--dump-dom", url_for(a.html, a)])
    a._dom = r.stdout or ""
    m = re.search(r'<html[^>]*data-overflow="([^"]*)"', r.stdout or "")
    if m and m.group(1) != "none":
        print(f"LAYOUT WARNING: content overflows its frame on {m.group(1)}. Shorten copy, drop rows or split the slide/page, then render again.")
        return False
    if m: print("layout: no overflow")
    return True


def contrast_check(a):
    """Text on image grounds (duo figures and captions, source lines): render each slide with that text hidden, sample
    the real pixels behind every line of it, and compare the text colour with the worst 5% of them (grain included).
    WCAG: 4.5:1 under 24px, 3:1 at 24px and up. Cover and closing display type is the approved report design."""
    import html as _h
    m = re.search(r'data-textboxes="([^"]*)"', getattr(a, "_dom", ""))
    if not m: return True
    boxes = json.loads(_h.unescape(m.group(1)))
    if not boxes: return True
    try:
        from PIL import Image
        import numpy as np
    except ImportError:
        print("contrast: skipped (pip install pillow numpy)"); return True
    def lum(px):
        c = px / 255.0; c = np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
        return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]
    bad, worst, tmp = [], None, pathlib.Path(tempfile.mkdtemp())
    for n in sorted({b[0] for b in boxes}):
        shot = tmp / f"probe-{n}.png"
        a2 = argparse.Namespace(**{**vars(a), "scale": 1, "query": None})
        png(a2, {"slide": str(n), "probe": "1"}, shot, 1600, 900)
        img = np.asarray(Image.open(shot).convert("RGB")).astype(float)
        for _, label, x, y, w, h, fs, col in [b for b in boxes if b[0] == n]:
            reg = img[max(0, y):y + h, max(0, x):x + w]
            if reg.size == 0: continue
            rgb = np.array([float(v) for v in re.findall(r"[\d.]+", col)[:3]])
            Lt = float(lum(rgb[None, :])[0]); Lb = lum(reg)
            Lw = float(np.percentile(Lb, 95)) if Lt > 0.5 else float(np.percentile(Lb, 5))
            ratio = (max(Lt, Lw) + 0.05) / (min(Lt, Lw) + 0.05); need = 3.0 if fs >= 24 else 4.5
            if worst is None or ratio / need < worst[0]: worst = (ratio / need, n, label, ratio, need)
            if ratio < need: bad.append(f"slide {n} {label} {ratio:.1f}:1 (needs {need}:1)")
    shutil.rmtree(tmp, ignore_errors=True)
    if bad:
        print("CONTRAST WARNING: text on an image ground is too low in contrast: " + "; ".join(sorted(set(bad))[:8])
              + ". Put it on a white card or use ink text, or make it larger.")
        return False
    print(f"contrast: text on image grounds ok (tightest: slide {worst[1]} {worst[2]} {worst[3]:.1f}:1, needs {worst[4]}:1)")
    return True


def png(a, extra=None, out=None, w=None, h=None):
    out = pathlib.Path(out or a.out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    w = w or a.w; h = h or a.h
    q = dict(urllib.parse.parse_qsl(a.query)) if getattr(a, "query", None) else {}
    if extra: q.update(extra)
    chrome([f"--force-device-scale-factor={a.scale}", f"--window-size={w},{h}", f"--screenshot={out}", url_for(a.html, a, q)])
    if not out.exists(): sys.exit(f"Chrome did not write {out}")
    print(f"wrote {out}")


def deck(a):
    src = pathlib.Path(a.html).read_text()
    m = re.search(r'<script type="application/json" id="deck">(.*?)</script>', src, re.S)
    n = len(json.loads(m.group(1))["slides"])
    od = pathlib.Path(a.out); od.mkdir(parents=True, exist_ok=True)
    for i in range(1, n + 1):
        png(a, {"slide": str(i)}, od / f"slide-{i:02d}.png", 1600, 900)
    layout_check(a)
    contrast_check(a)


KIT = pathlib.Path(__file__).resolve().parents[2]
TEMPLATES = {"one-pager": "pdf/one-pager.html", "press-release": "pdf/press-release.html", "brochure": "brochure/brochure.html",
             "bifold": "brochure/bifold.html", "deck": "slides/deck.html", "email": "email/header.html"}


def init(a):
    """Copy a template, report.css and the kit assets into workdir with paths rewritten to the local copies."""
    src = KIT / "templates" / TEMPLATES[a.template]
    wd = pathlib.Path(a.workdir); wd.mkdir(parents=True, exist_ok=True)
    fix = lambda s: s.replace("../../assets/", "assets/").replace("../pdf/report.css", "report.css")
    dest = wd / (a.name or src.name)
    if dest.exists() and not a.force: sys.exit(f"{dest} exists (use --force to overwrite)")
    dest.write_text(fix(src.read_text()))
    if a.template == "email":  # emails use hosted images only; just the logo for local screenshots
        shutil.copytree(KIT / "assets/logos", wd / "assets/logos", dirs_exist_ok=True)
        print(f"wrote {dest}. Screenshot: python3 {pathlib.Path(__file__).resolve()} png {dest} header.png --w 648 --h 520 --scale 2"); return
    css = KIT / "templates/pdf/report.css"
    (wd / "report.css").write_text(fix(css.read_text()))
    used = set(re.findall(r'assets/([\w-]+/[\w@.-]+)', dest.read_text() + (wd / "report.css").read_text()))
    shutil.copytree(KIT / "assets/logos", wd / "assets/logos", dirs_exist_ok=True)
    for rel in used | {"grounds/lorikeet-spectrum-hero.jpg", "grounds/lorikeet-spectrum-cta.jpg"}:
        if (KIT / "assets" / rel).exists():
            (wd / "assets" / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(KIT / "assets" / rel, wd / "assets" / rel)
    print(f"wrote {dest} (+ report.css and the assets it uses). To add a product still, copy it from {KIT / 'assets/product'} "
          f"into assets/product/. Render: python3 {pathlib.Path(__file__).resolve()} {'deck' if a.template == 'deck' else 'pdf'} {dest} <out>")


def fonts():
    found = {}
    try:
        out = subprocess.run(["fc-list"], capture_output=True, text=True).stdout
    except FileNotFoundError:
        out = ""
    if not out:
        dirs = [os.path.expanduser("~/Library/Fonts"), "/Library/Fonts", os.path.expanduser("~/.fonts"), os.path.expanduser("~/.local/share/fonts")]
        out = "\n".join(str(p) for d in dirs if os.path.isdir(d) for p in pathlib.Path(d).iterdir())
    for fam, pat in (("PP Cirka", r"cirka"), ("ABC Ginto", r"ginto")):
        found[fam] = bool(re.search(pat, out, re.I))
    for k, v in found.items(): print(f"{k}: {'installed' if v else 'not installed (fallback will be used)'}")
    if not all(found.values()):
        print("Lorikeet employees: install the fonts from the Drive folder named in reference/brand.md section 6. Others: the fallbacks are correct.")
    print("Not a Lorikeet employee? Render with --fallback-fonts even if the fonts show as installed: they are licensed to Lorikeet only.")
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    for name in ("pdf", "png", "deck"):
        p = sp.add_parser(name); p.add_argument("html"); p.add_argument("out")
        p.add_argument("--fallback-fonts", action="store_true"); p.add_argument("--fontdir")
        p.add_argument("--scale", type=float, default=2 if name == "png" else 1)
        p.add_argument("--size", choices=sorted(SIZES), default="slide" if name == "deck" else None)
        if name == "pdf": p.add_argument("--bleed", type=float, help="bleed in mm (e.g. 3); adds an 8mm slug with crop marks")
        if name == "png": p.add_argument("--w", type=int, default=1080); p.add_argument("--h", type=int, default=1080); p.add_argument("--query")
    sp.add_parser("fonts")
    pi = sp.add_parser("init"); pi.add_argument("template", choices=sorted(TEMPLATES)); pi.add_argument("workdir")
    pi.add_argument("--name", help="file name for the copy (default: the template's name)"); pi.add_argument("--force", action="store_true")
    a = ap.parse_args()
    if a.cmd == "fonts": fonts(); return
    if a.cmd == "init": init(a); return
    if a.cmd == "pdf": pdf(a)
    elif a.cmd == "png": png(a)
    else: deck(a)


if __name__ == "__main__":
    main()
