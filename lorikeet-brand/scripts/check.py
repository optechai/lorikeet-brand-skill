#!/usr/bin/env python3
"""Lorikeet brand checker.

  python3 check.py <file-or-folder> [...]            # check outputs (html, css, svg, md, txt, json, pdf, zip)
  python3 check.py --urls [assets.json]              # HEAD every asset URL (hosted:false ones are reported, not failed)
  python3 check.py --profile report page.html        # force a profile (otherwise read from <meta name="brand-profile">)
  python3 check.py out/ --source report.txt          # every % in the outputs must appear verbatim in the source text
  python3 check.py out/ --removed removed.txt        # figures (one per line) that must never appear

Checks: palette-only hex (with scoped exceptions per profile), em and en dashes (verbatim quotes in <q>/<blockquote>
are exempt), the logo used as a file (no retyped wordmark), font files or embedded font data, text contrast in CSS
rules, slop heuristics (uppercase tag labels, divider lines, bordered cards with shadows, off-brand fonts, italics),
outbound links without UTM parameters, % figures missing from --source, --removed figures, leftover placeholders, and the
pill rule (the one pill is .cover-pill on the cover, top right; any other pill, eyebrow or label pill fails). Exit code 1 on any FAIL.
"""
import argparse, json, html as H, io, os, pathlib, re, sys, urllib.request, zipfile

HERE = pathlib.Path(__file__).resolve().parent
FONT_EXT = {".otf", ".ttf", ".woff", ".woff2", ".eot"}
PROFILE_SCOPES = {"general": {"general"}, "report": {"general", "report"}, "email": {"general"},
                  "product-ui": {"general", "product-ui"}, "figma": {"general", "figma"},
                  "tokens": {"general", "report", "product-ui", "figma"}}
OK_FONTS = {"pp cirka", "lk lining figures", "abc ginto", "abc ginto normal", "georgia", "times new roman", "helvetica", "helvetica neue", "arial",
            "serif", "sans-serif", "inter", "system-ui", "-apple-system", "blinkmacsystemfont", "inherit", "initial", "monospace",
            "menlo", "ui-monospace", "segoe ui"}


def load_tokens(path=None):
    cands = [path] if path else [HERE.parent / "reference/tokens.json", HERE.parent / "dist/tokens.json"]
    for c in cands:
        if c and pathlib.Path(c).exists():
            return json.loads(pathlib.Path(c).read_text())
    sys.exit("tokens.json not found; pass --tokens")


class Report:
    def __init__(self): self.rows = []; self.fails = 0; self.warns = 0
    def add(self, level, f, msg):
        self.rows.append((level, f, msg))
        if level == "FAIL": self.fails += 1
        elif level == "WARN": self.warns += 1


def hexnorm(h):
    h = h.lstrip("#").upper()
    if len(h) == 3: h = "".join(c * 2 for c in h)
    if len(h) == 8: h = h[:6]
    return "#" + h


def lum(h):
    h = hexnorm(h)[1:]
    def ch(c):
        c = int(c, 16) / 255; return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = ch(h[0:2]), ch(h[2:4]), ch(h[4:6]); return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + 0.05) / (y + 0.05)


HEX_RE = re.compile(r'(?<![&\w/=])(?<!href=")(?<!url\()#([0-9A-Fa-f]{8}|[0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})(?![0-9A-Za-z_-])')
RGB_RE = re.compile(r'rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*(?:,\s*([\d.]+)\s*)?\)')


class Checker:
    outsider = False

    def __init__(self, tokens, forced_profile=None, source_text=None, removed=None):
        self.t = tokens; self.forced = forced_profile; self.r = Report()
        self.source = re.sub(r"\s+", " ", source_text) if source_text else None; self.removed = removed or []
        self.colors = {hexnorm(v["hex"]): (k, v["scope"]) for k, v in tokens["color"].items()}
        self.ground = {hexnorm(v["hex"]) for v in tokens["gradient"]["hues"].values()}

    # ---------- helpers ----------
    def profile(self, text):
        if self.forced: return self.forced
        m = re.search(r'<meta name="brand-profile" content="([\w-]+)"', text) or re.search(r'brand-profile:\s*([\w-]+)', text)
        return m.group(1) if m else "general"

    def check_hex(self, f, text, profile):
        allowed = PROFILE_SCOPES.get(profile, {"general"})
        seen = set()
        cands = [m.group(0) for m in HEX_RE.finditer(text)]
        for m in RGB_RE.finditer(text):
            a = float(m.group(4)) if m.group(4) else 1
            if a >= 0.9: cands.append("#%02X%02X%02X" % tuple(int(m.group(i)) for i in (1, 2, 3)))
        for raw in cands:
            h = hexnorm(raw)
            if h in seen: continue
            seen.add(h)
            if h in self.ground: continue
            if h not in self.colors:
                self.r.add("FAIL", f, f"{h} is not a Lorikeet palette colour"); continue
            tok, scope = self.colors[h]
            if scope not in allowed:
                lvl = "WARN" if scope == "figma" else "FAIL"
                self.r.add(lvl, f, f"{h} ({tok}) is scoped to '{scope}' and this file's profile is '{profile}'")

    def check_dashes(self, f, text, is_html=False):
        body = text
        if is_html:
            body = re.sub(r'<(q|blockquote)\b.*?</\1>', ' ', body, flags=re.S | re.I)
        for ch, name in (("\u2014", "em dash"), ("\u2013", "en dash"), ("&" + "mdash;", "em dash"), ("&" + "ndash;", "en dash")):
            n = body.count(ch)
            if n: self.r.add("FAIL", f, f"{n} {name}(es); rewrite with a colon, comma, full stop or hyphen")
        if is_html:
            vis = re.sub(r'\u201c[^\u201d]*\u201d|&ldquo;.*?&rdquo;', ' ', re.sub(r'<(script|style)\b.*?</\1>|<[^>]+>', ' ', body, flags=re.S | re.I))
            n = len(re.findall(r'\w \s?-\s? \w|\w  ?- \w', vis))
            if n: self.r.add("WARN", f, f"{n} spaced hyphen(s) used as a dash; rewrite with a colon, comma or full stop")
        for esc, name in (("\\u2014", "em dash"), ("\\u2013", "en dash")):
            if esc in body and not str(f).endswith(".py"): self.r.add("FAIL", f, f"escaped {name} ({esc}) in the content")

    def check_placeholders(self, f, text):
        for pat, lvl in ((r'\{\{[^}]+\}\}', "FAIL"), (r'\bTODO\b|(?i:lorem ipsum)|\bTK\b(?!\w)', "FAIL")):
            if re.search(pat, text): self.r.add(lvl, f, f"placeholder left in: {re.search(pat, text).group(0)}")

    def check_fontdata(self, f, text):
        if re.search(r'data:(font|application/(x-)?font)[^;]*;base64', text): self.r.add("FAIL", f, "embedded font data (base64): licensed fonts must not be bundled")
        if re.search(r'@font-face\s*\{[^}]*url\(\s*[\'"]?(?![\'"]\s*\+)[^\'")+]+\.(woff2?|otf|ttf|eot)', text):
            self.r.add("FAIL", f, "@font-face points at a bundled font file; fonts load from the system or render.py --fontdir")

    def css_rules(self, text):
        css = " ".join(re.findall(r'<style[^>]*>(.*?)</style>', text, re.S)) if "<style" in text else text
        rules = re.findall(r'([^{}]+)\{([^{}]*)\}', css)
        for m in re.finditer(r'<([a-z0-9]+)[^>]*\sstyle="([^"]*)"', text): rules.append((m.group(1) + "[style]", m.group(2)))
        return rules

    def check_css(self, f, text, profile):
        relaxed = profile in ("report", "email")
        for sel, decl in self.css_rules(text):
            d = decl.lower(); sel = sel.strip()[:60]
            if "@" in sel: continue
            fam = re.search(r'font-family\s*:\s*([^;]+)', d)
            if fam and "var(" not in fam.group(1):
                for n in [x.strip().strip("'\"") for x in fam.group(1).split(",")]:
                    if n and n not in OK_FONTS: self.r.add("FAIL", f, f"off-brand font '{n}' in {sel}")
            if not relaxed:
                if "text-transform:uppercase" in d.replace(" ", ""): self.r.add("FAIL", f, f"uppercase label style in {sel} (tags/eyebrows are slop)")
                if re.search(r'border-(top|bottom|left|right)\s*:\s*[\d.]+px\s+(solid|dashed|dotted)', d): self.r.add("FAIL", f, f"divider line in {sel}")
                if re.search(r'(?<![-\w])border\s*:\s*[\d.]+px\s+(solid|dashed)', d) and "box-shadow" in d: self.r.add("FAIL", f, f"bordered card with a shadow in {sel}")
                elif re.search(r'(?<![-\w])border\s*:\s*[\d.]+px\s+(solid|dashed)', d): self.r.add("WARN", f, f"bordered container in {sel}; cards have no border")
                if "font-style:italic" in d.replace(" ", ""): self.r.add("WARN", f, f"italic in {sel}")
                if re.search(r'letter-spacing\s*:\s*0?\.(0[6-9]|[1-9])', d) and re.search(r'border-radius\s*:\s*9\d\d', d): self.r.add("FAIL", f, f"tracked pill label in {sel}")
            # contrast
            col = re.search(r'(?<![-\w])color\s*:\s*(#[0-9a-f]{3,8})\b', d)
            bg = re.search(r'background(?:-color)?\s*:\s*(#[0-9a-f]{3,8})\b', d)
            if col and bg:
                r = contrast(col.group(1), bg.group(1))
                fs = re.search(r'font-size\s*:\s*([\d.]+)px', d); big = fs and float(fs.group(1)) >= 24
                need = 3 if big else 4.5
                if r < need: self.r.add("FAIL", f, f"contrast {r:.2f}:1 for {col.group(1)} on {bg.group(1)} in {sel} (needs {need}:1)")

    def visible(self, text):
        out = H.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style)\b.*?</\1>', ' ', text, flags=re.S | re.I)))
        m = re.search(r'<script type="application/json" id="deck">(.*?)</script>', text, re.S)
        if m:
            def walk(o):
                if isinstance(o, str): yield o
                elif isinstance(o, dict): yield from (y for v in o.values() for y in walk(v))
                elif isinstance(o, list): yield from (y for v in o for y in walk(v))
            d = json.loads(m.group(1))
            def sq(s):  # the deck template curls straight quotes at render time (same rules as its sq())
                s = re.sub(r"(\w)'(\w)", "\\1\u2019\\2", s); s = re.sub(r"(^|[\s(\[])'", "\\1\u2018", s); s = s.replace("'", "\u2019")
                s = re.sub(r'(^|[\s(\[])"', "\\1\u201c", s); return s.replace('"', "\u201d")
            out += " " + " ".join(sq(x) for x in walk(d))
            for s in d.get("slides", []):  # chart values are numbers in the JSON; check them as the figures they render
                if s.get("pattern") == "chart":
                    out += " " + " ".join(f"{r[1]}{s.get('unit', '%')}" for r in s.get("rows", []) if len(r) > 1)
        return out

    @staticmethod
    def strip_axis_ticks(text):
        """Chart axis ticks (3+ evenly stepped percentages in a row, e.g. 30% 40% 50% 60%) are scale labels, not findings."""
        toks = list(re.finditer(r'(\d+(?:\.\d+)?)%', text)); drop = set(); i = 0
        while i < len(toks) - 2:
            j = i
            while j + 1 < len(toks) and not text[toks[j].end():toks[j + 1].start()].strip():
                a, b = float(toks[j].group(1)), float(toks[j + 1].group(1))
                if j > i and round(b - a, 6) != round(float(toks[i + 1].group(1)) - float(toks[i].group(1)), 6): break
                if b <= a: break
                j += 1
            if j - i >= 2: drop.update(range(i, j + 1)); i = j + 1
            else: i += 1
        out, last = [], 0
        for k, m in enumerate(toks):
            if k in drop: out.append(text[last:m.start()]); last = m.end()
        out.append(text[last:]); return "".join(out)

    def check_figures(self, f, text):
        text = self.strip_axis_ticks(re.sub(r'\s+', ' ', text))
        if self.source is not None:
            have = set(re.findall(r'(?<![\w.])\d+(?:\.\d+)?%', re.sub(r'\s+%', '%', self.source)))
            missing = sorted({p for p in re.findall(r'(?<![\w.])\d+(?:\.\d+)?%', text) if p not in have})
            if missing: self.r.add("FAIL", f, f"% not found verbatim in --source: {', '.join(missing[:12])}")
        for fig in self.removed:
            if fig and fig in text: self.r.add("FAIL", f, f"removed figure {fig} is back")

    def check_quotes(self, f, text):
        """Rendered copy uses typographic quotes (’ ‘ “ ”), never straight ' or "."""
        t = re.sub(r"\s+", " ", text)
        hits = [t[max(0, m.start() - 18):m.end() + 18].strip() for m in re.finditer(r"['\"]", t)]
        if hits: self.r.add("FAIL", f, f"{len(hits)} straight quote(s) in visible copy, e.g. {hits[0]!r} (use ’ ‘ “ ”; templates/lib/smartquotes.py)")

    UTM_KEYS = ("utm_source", "utm_medium", "utm_campaign", "utm_content")

    def utm_problem(self, url):
        import urllib.parse as up
        q = up.parse_qs(up.urlsplit(url).query, keep_blank_values=True)
        bad = [k for k in q if k.startswith(("amp;", "utm_")) and k not in self.UTM_KEYS] + [v for vs in q.values() for v in vs if "__" in v or "&" in v]
        if bad: return f"malformed query ({', '.join(map(str, bad[:3]))})"
        miss = [k for k in self.UTM_KEYS if not (q.get(k) and q[k][0].strip())]
        return f"missing {', '.join(miss)}" if miss else None

    def check_utms(self, f, text):
        for u in set(re.findall(r'href="(https?://[^"]+)"', text)):
            u2 = H.unescape(u); prob = self.utm_problem(u2)
            if prob: self.r.add("FAIL", f, f"outbound link UTMs {prob}: {u2[:90]}")

    def check_logo_html(self, f, text):
        if re.search(r'<(?:div|span|a|p|h\d)[^>]*class="[^"]*(logo|wordmark|brandmark)[^"]*"[^>]*>\s*Lorikeet\s*<', text, re.I):
            self.r.add("FAIL", f, "the wordmark is typed as text; use the logo file")
        hosted = getattr(self, "_logo_urls", None)
        if hosted is None:
            hosted = self._logo_urls = set()
            for c in (HERE.parent / "reference/assets.json", HERE.parent / "dist/assets.json"):
                if c.exists():
                    hosted |= set(re.findall(r'https://framerusercontent\.com/assets/[\w-]+\.(?:svg|png)', c.read_text())); break
        if re.search(r'<body', text, re.I) and not (re.search(r'lorikeet-(logo|icon|app-icon)[\w@.-]*\.(svg|png|jpg)|id="lk-logo"|<svg[^>]*aria-label="Lorikeet"', re.sub(r'<!--.*?-->', '', text, flags=re.S)) or any(u in text for u in hosted)):
            self.r.add("WARN", f, "no Lorikeet logo file referenced")

    PILL_CLS = re.compile(r'(?i)(pill|eyebrow|kicker|badge|chip)')
    SECTION_RE = re.compile(r'<section\b|<div class="(?:pnl|page)\b')

    def check_pills(self, f, text):
        """Brand rule: the eyebrow/date pill appears ONLY on the cover/hero, top right (class cover-pill). Nowhere else."""
        body = re.sub(r'<!--.*?-->', ' ', text, flags=re.S)
        for m in re.finditer(r'class=\\?["\']([^"\'\\]*)', body):
            for tok in m.group(1).split():
                if tok != "cover-pill" and self.PILL_CLS.search(tok):
                    self.r.add("FAIL", f, f"pill/eyebrow element .{tok}: the only pill is .cover-pill on the cover, top right"); break
        markup = re.sub(r'<(script|style)\b.*?</\1>', ' ', body, flags=re.S | re.I)
        hits = [m.start() for m in re.finditer(r'class="[^"]*\bcover-pill\b', markup)]
        if len(hits) > 1: self.r.add("FAIL", f, f"{len(hits)} cover pills; one only, on the cover")
        if hits:
            secs = [m.start() for m in re.finditer(r'<section\b', markup)]
            if len(secs) > 1 and hits[0] > secs[1]: self.r.add("FAIL", f, "cover-pill is not on the first page or slide (the cover)")
        for sel, decl in self.css_rules(body):
            d = decl.replace(" ", "").lower(); s = sel.strip()[:60]
            if "cover-pill" in sel and re.search(r'(?<![-\w])left:', d): self.r.add("FAIL", f, f"cover-pill positioned from the left in {s}; it sits top right")
            if "[style]" in sel and re.search(r'border-radius:9\d\dpx', d) and re.search(r'(?<![-\w])color:var\(--blue\)|(?<![-\w])color:#4348dc', d):
                self.r.add("FAIL", f, f"inline pill-styled label ({s}): no pills outside the cover top right")
            elif ("cover-pill" not in sel and not re.search(r'btn|button|track|bar|\.t\b|hb-|tr\b|\.b\b|dot|nav', sel)
                  and re.search(r'border-radius:9\d\d', d) and re.search(r'font-size:', d) and re.search(r'(?<![-\w])color:var\(--blue\)|(?<![-\w])color:#4348dc', d)):
                self.r.add("WARN", f, f"pill-like label style in {s}; pills appear only on the cover, top right")
        m = re.search(r'<script type="application/json" id="deck">(.*?)</script>', body, re.S)
        if m:
            try: d = json.loads(m.group(1))
            except ValueError: d = {}
            for i, s in enumerate(d.get("slides", []), 1):
                if "eyebrow" in s: self.r.add("FAIL", f, f"slide {i} ({s.get('pattern')}) has an eyebrow: no eyebrows on slides")
                if "pill" in s and s.get("pattern") != "cover": self.r.add("FAIL", f, f"slide {i} ({s.get('pattern')}) has a pill: only the cover has one")

    LOCKUP_AR, ICON_AR = 3640 / 760, 736 / 936  # width / height of the logo files

    def check_logo_size(self, f, text):
        """Print pages (class="page"): lockup >= 15mm wide, icon alone >= 5mm wide. Screen HTML: >= 24px tall."""
        if re.search(r'<td|<table', text, re.I): return  # email: sized by width attribute, checked by eye
        prt = 'class="page' in text; px_mm = 25.4 / 96; hs = []
        for sel, decl in self.css_rules(text):
            m = re.search(r'(?<![-\w])height\s*:\s*([\d.]+)px', decl)
            if m and re.search(r'\.logo\b', sel) and "[style]" not in sel: hs.append(("lockup", float(m.group(1)), sel.strip()[:40]))
        for m in re.finditer(r'<img[^>]*src="[^"]*lorikeet-(logo|icon)[^"]*"[^>]*>', text):
            h = re.search(r'height\s*:\s*([\d.]+)px', m.group(0))
            if h: hs.append(("lockup" if m.group(1) == "logo" else "icon", float(h.group(1)), "img"))
        for kind, h, where in hs:
            if prt:
                w_mm = h * (self.LOCKUP_AR if kind == "lockup" else self.ICON_AR) * px_mm; need = 15 if kind == "lockup" else 5
                if w_mm < need: self.r.add("FAIL", f, f"{kind} {w_mm:.1f}mm wide in print ({where}); minimum {need}mm wide")
            elif h < 24: self.r.add("FAIL", f, f"logo {h:g}px tall on screen ({where}); minimum 24px")

    # ---------- per type ----------
    def text_file(self, f, text, kind):
        self.check_fontdata(f, text)
        # embedded images (self-contained starters): check everything except the base64 payloads
        text = re.sub(r'(data:image/[\w.+-]+;base64,)[A-Za-z0-9+/=]+', r'\1', text)
        prof = self.profile(text)
        self.check_dashes(f, text, kind == "html")
        self.check_placeholders(f, text)
        if kind in ("html", "css", "svg"):
            self.check_hex(f, text, prof)
            self.check_css(f, text, prof)
        if kind == "html":
            vis = self.visible(re.sub(r'<(code|pre)\b.*?</\1>', ' ', text, flags=re.S | re.I))
            self.check_logo_html(f, text); self.check_logo_size(f, text); self.check_pills(f, text); self.check_utms(f, text); self.check_figures(f, vis); self.check_quotes(f, vis)

    def pdf(self, f):
        try:
            from pypdf import PdfReader
        except ImportError:
            self.r.add("WARN", f, "pypdf not installed; PDF text not checked (pip install pypdf)"); return
        rd = PdfReader(str(f)); text = "\n".join((p.extract_text() or "") for p in rd.pages)
        self.check_dashes(f, text); self.check_placeholders(f, text); self.check_figures(f, text); self.check_quotes(f, text)
        for page in rd.pages:
            for a in (page.get("/Annots") or []):
                uri = (a.get_object().get("/A") or {}).get("/URI")
                if uri and str(uri).startswith("http"):
                    prob = self.utm_problem(str(uri))
                    if prob: self.r.add("FAIL", f, f"PDF link UTMs {prob}: {str(uri)[:90]}")
        sizes = {(round(float(pg.mediabox.width)), round(float(pg.mediabox.height))) for pg in rd.pages}
        ok = {(595, 842), (842, 595), (1200, 675)}
        for s in sizes:
            if s not in ok and not (s[0] > 595 and s[1] > 842 and self.bleed_ok(s)):
                self.r.add("FAIL", f, f"page size {s[0]} x {s[1]} pt: PDFs are A4 (595 x 842), A4 landscape, or 1600 x 900 slides")
        fonts = set()
        def scan(res, depth=0):
            res = res.get_object() if res is not None else {}
            for fo in ((res.get("/Font") or {}).get_object() if res.get("/Font") else {}).values():
                fo = fo.get_object(); fd = fo.get("/FontDescriptor")
                nm = fo.get("/BaseFont") or (fd.get_object().get("/FontName") if fd else None) or fo.get("/Name") or ""
                if str(nm): fonts.add(str(nm).split("+")[-1].lstrip("/"))
            if depth < 4:
                for xo in ((res.get("/XObject") or {}).get_object() if res.get("/XObject") else {}).values():
                    xr = xo.get_object().get("/Resources")
                    if xr is not None: scan(xr, depth + 1)
        for pg in rd.pages: scan(pg.get("/Resources"))
        brand = sorted(x for x in fonts if re.search(r"cirka|ginto", x, re.I))
        if self.outsider and brand: self.r.add("FAIL", f, f"licensed brand fonts embedded ({', '.join(brand)}); outsiders render with --fallback-fonts")
        self.r.add("INFO", f, f"{len(rd.pages)} page(s); fonts: {', '.join(sorted(fonts)) or 'none'}")

    @staticmethod
    def bleed_ok(s):
        return any(abs(s[0] - w - 2 * b) < 3 and abs(s[1] - h - 2 * b) < 3 for w, h in ((595, 842), (842, 595)) for b in (8.5 + 22.7, 22.7 + 8.5))

    def zip(self, f):
        z = zipfile.ZipFile(f)
        for n in z.namelist():
            if pathlib.Path(n).suffix.lower() in FONT_EXT: self.r.add("FAIL", f, f"font file in zip: {n}")
            if n.endswith((".md", ".html", ".css")):
                t = z.read(n).decode("utf8", "ignore")
                if "\u2014" in t or "\u2013" in t: self.r.add("FAIL", f, f"dash in {n}")
                self.check_fontdata(f"{f}:{n}", t)
        mb = f.stat().st_size / 1e6
        self.r.add("WARN" if mb > 25 else "INFO", f, f"zip size {mb:.1f} MB")

    def path(self, p):
        p = pathlib.Path(p)
        if p.is_dir():
            for q in sorted(p.rglob("*")):
                if q.is_file() and not any(s in q.parts for s in (".venv", "__pycache__", ".git", "node_modules")): self.path(q)
            return
        ext = p.suffix.lower()
        if ext in FONT_EXT: self.r.add("FAIL", p, "font file present: licensed fonts never ship"); return
        if ext in (".html", ".htm"): self.text_file(p, p.read_text(errors="ignore"), "html")
        elif ext in (".css", ".svg"): self.text_file(p, p.read_text(errors="ignore"), ext[1:])
        elif ext == ".txt" and "<!DOCTYPE html" in p.read_text(errors="ignore")[:200]: self.text_file(p, p.read_text(errors="ignore"), "html")  # HTML served as text
        elif ext in (".md", ".txt", ".json", ".py", ".yml", ".yaml"):
            t = p.read_text(errors="ignore"); self.check_dashes(p, t); self.check_fontdata(p, t)
            if ext == ".json":
                try: d = json.loads(t)
                except ValueError: d = None
                if isinstance(d, dict) and isinstance(d.get("cards"), list):  # social card spec: what lands on the images
                    def walk(o, k=None):
                        if isinstance(o, str):
                            if k not in ("name", "type", "format", "ground", "source"): yield o
                        elif isinstance(o, dict): yield from (y for kk, v in o.items() for y in walk(v, kk))
                        elif isinstance(o, list): yield from (y for v in o for y in walk(v, k))
                    vis = " ".join(walk(d["cards"])); self.check_figures(p, vis)  # the renderer curls quotes itself
            if ext in (".md", ".txt"): self.check_placeholders(p, t)
        elif ext == ".pdf": self.pdf(p)
        elif ext == ".zip": self.zip(p)


def check_urls(assets_path):
    a = json.loads(pathlib.Path(assets_path).read_text()); fails = 0
    for item in a["assets"]:
        for f in item["files"]:
            u = f["url"]; code = None
            for method in ("HEAD", "GET"):
                try:
                    req = urllib.request.Request(u, method=method, headers={"User-Agent": "lorikeet-brand-check/0.1", "Range": "bytes=0-0"})
                    code = urllib.request.urlopen(req, timeout=20).status; break
                except urllib.error.HTTPError as e: code = e.code
                except Exception as e: code = str(e)[:40]
            ok = code in (200, 206)
            if f.get("hosted"):
                print(f"{'OK  ' if ok else 'FAIL'} {code} {u}"); fails += 0 if ok else 1
            else:
                print(f"UPLOAD {code} {u} (hosted:false, upload in ship phase)")
    print(f"\n{fails} hosted URL(s) failing"); return fails


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*"); ap.add_argument("--profile", choices=sorted(PROFILE_SCOPES)); ap.add_argument("--tokens")
    ap.add_argument("--urls", nargs="?", const="auto"); ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--source", action="append", help="source text file(s): every %% in the outputs must appear in them")
    ap.add_argument("--removed", help="file of removed figures, one per line, that must never appear")
    ap.add_argument("--outsider", action="store_true", help="fail if a PDF embeds the licensed brand fonts (non-employees)")
    a = ap.parse_args()
    if a.urls:
        p = a.urls if a.urls != "auto" else next(x for x in (HERE.parent / "reference/assets.json", HERE.parent / "dist/assets.json") if x.exists())
        sys.exit(1 if check_urls(p) else 0)
    if not a.paths: ap.error("give files or folders to check")
    src = None
    if a.source:
        src = ""
        for sp in a.source:
            t = pathlib.Path(sp).read_text(errors="ignore")
            if sp.endswith((".html", ".htm")): t = H.unescape(re.sub(r"<[^>]+>", " ", t))
            src += " " + t
    removed = [l.split("#")[0].strip().split(":")[-1] for l in pathlib.Path(a.removed).read_text().splitlines()] if a.removed else []
    c = Checker(load_tokens(a.tokens), a.profile, src, [r for r in removed if r]); c.outsider = a.outsider
    for p in a.paths: c.path(p)
    for lvl, f, msg in c.r.rows:
        if a.quiet and lvl == "INFO": continue
        print(f"{lvl:4} {f}: {msg}")
    print(f"\n{'FAIL' if c.r.fails else 'PASS'}: {c.r.fails} fail, {c.r.warns} warn")
    sys.exit(1 if c.r.fails else 0)


if __name__ == "__main__":
    main()
