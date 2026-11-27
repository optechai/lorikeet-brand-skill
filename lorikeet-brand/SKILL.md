---
name: lorikeet-brand
description: Make on-brand Lorikeet material as custom-coded output (HTML slide decks, A4 PDF one-pagers, reports and brochures, social cards, gradient grounds, email headers, web section mock-ups) from Lorikeet's brand tokens, real logo and product UI files, and tested templates in the research-report design system, then check it. Use whenever someone asks for anything visual or written that carries the Lorikeet brand (lorikeetcx.ai).
---

# Lorikeet brand

This skill holds Lorikeet's brand system and the templates to apply it. `reference/brand.md` is the full guide (the
same file published at https://www.lorikeetcx.ai/brand.md); `reference/tokens.json`, `reference/tokens.css` and
`reference/assets.json` are its machine-readable parts. Read the sections a task needs rather than relying on memory.

## Non-negotiable rules

- No em dashes or en dashes in anything Lorikeet writes (verbatim customer quotes keep theirs).
- Every % figure appears verbatim in its published source; nothing rounded, derived or invented.
- Figures removed from a published report never come back. (`check.py --removed` runs on Lorikeet's internal list in
  the private reports repo; outside Lorikeet, use only the published source and skip it.)
- Logo minimum: 24px tall on screen; in print 15mm wide for the logo lockup, 5mm wide for the icon alone.
- UTM parameters on every outbound link (utm_source, utm_medium, utm_campaign, utm_content).
- One idea per slide or graphic.
- The eyebrow/date pill (white, Blue Ginto text, e.g. "November 2026 Report") appears ONLY on the hero or cover, top
  right (class `cover-pill`). Never above section titles, on other slides, brochure or one-pager pages, cards, social
  graphics or email. `check.py` fails any other pill.
- Cover quote cards and chat bubbles carry only the quote: no label or uppercase speaker line (no "In their own words").
- Source lines: a small footer source line only on deck slides that present data (stat, duo, chart, findings,
  verbatims; the deck template adds it from the top-level "source"); none on cover, section, statement, quote, product
  or closing slides, and never on social images (the source goes in the post text).
- No decorative tags, numbering or dividers (numbered markers only for a real sequence).
- All-white logo on the spectrum and dark grounds; colour logo on white and the dotted page. Never the colour logo on the spectrum.

## How outputs are made

Everything is custom-coded by you, the person's agent, from this kit: slides are HTML decks (exported to PDF or PNG
when needed), documents and brochures are HTML pages printed to PDF, social cards and grounds are rendered images.
Nothing is made in PowerPoint, Word or Google Slides. **PDFs are always A4.** The design language is Lorikeet's
research-report system: a dotted #FAFAFA page with white cards, Cirka headlines and blue figures, and the real
photographic spectrum image (never a CSS gradient) on covers, hero figures, pull quotes and closing blocks.

## Workflow

0. **Set up once.** Python 3 with `pip install pypdf pillow numpy` (the checker and renderers need them), plus Google
   Chrome or Chromium. Use the same interpreter for every command below.
1. **Read the tokens and rules.** Open `reference/brand.md`: sections 4 (colour), 6 (type), 7 (layout), 8 (components)
   and 11 (slop list) apply to everything; section 12 has the recipe for the output type. Claims come only from
   section 1 "Approved facts" or published lorikeetcx.ai pages.
2. **Pick the template:**

   | Output | Template | Render |
   |---|---|---|
   | Slide deck (HTML, 1600 x 900) | `templates/slides/deck.html` (edit its JSON block; 14 patterns) | `python3 templates/lib/render.py deck deck.html out/` (PNGs) or `render.py pdf deck.html deck.pdf --size slide` |
   | PDF one-pager (A4) | `templates/pdf/one-pager.html` + `report.css` | `python3 templates/lib/render.py pdf one-pager.html out.pdf [--bleed 3]` |
   | Brochure or report-style PDF (A4 pages) | `templates/brochure/brochure.html` + `templates/pdf/report.css` | `render.py pdf brochure.html out.pdf [--bleed 3]` |
   | Press release (A4, page 1) | `templates/pdf/press-release.html` + `report.css` | `render.py pdf press-release.html out.pdf` |
   | Bifold brochure (A4 landscape, folds to A5) | `templates/brochure/bifold.html` | `render.py pdf bifold.html out.pdf --size a4-landscape` |
   | Social cards | `templates/social/render.py` + a JSON spec like `templates/social/example.json` | `python3 templates/social/render.py spec.json out/` |
   | Gradient ground | `templates/gradient/make_gradient.py` (`gradient.html` to preview) | `python3 templates/gradient/make_gradient.py --preset blue-pink --size 1080x1080 --out out/bp` (presets first; `--hues` for other mixes) |
   | Email header | `templates/email/header.html` | `render.py png header.html header.png --w 648 --h 520 --scale 2`; send through the email tool |

3. **Fill the content.** Start every HTML piece with
   `python3 templates/lib/render.py init <one-pager|press-release|brochure|bifold|deck|email> <your-folder>`: it copies
   the template, `report.css` and the logos, grounds and product stills into your folder with the paths rewritten, so
   the source renders from there and can be handed over as one folder. Keep the structure; replace every word of the
   sample copy (it is example text, not approved copy for your piece). Use the logo file, never typed text. Product UI only from `assets/product/` or the URLs in
   assets.json, never drawn or generated.
4. **Render.** `templates/lib/render.py` drives headless Chrome (Google Chrome, Chromium or Playwright's chromium; set
   `CHROME=` to override). `--bleed 3` adds 3mm bleed and crop marks for print. After every `pdf` or `deck` render it
   prints `layout: no overflow` or `LAYOUT WARNING: ... slide 5 (chartcard)`; a warning means copy runs past a slide
   frame or into a page footer, so shorten it, drop rows or split the slide before going on.
5. **Check.** `python3 scripts/check.py <your folder> [--source <source text file>] [--removed <file>] [--outsider]`.
   Point it at the source HTML and JSON as well as the PDFs and PNGs: it cannot read text inside images, so social
   figures are checked through `spec.json`. It fails on off-palette or out-of-scope hex, em or en dashes, outbound
   links missing any of the four UTMs or with a malformed query, retyped wordmarks, font files, low contrast, slop,
   PDFs that are not A4 (or 1600 x 900 slides), and (with `--source`) any % that is not in the source text.
   `--outsider` also fails a PDF that embeds the licensed fonts. It warns on spaced hyphens used as dashes and fails a
   logo below the print minimum. `--removed` is for Lorikeet's internal report workflow only. Deck renders also print
   `contrast: ...` or `CONTRAST WARNING` for text on the spectrum (duo figures and captions, source lines), measured
   against the real pixels behind it. Fix and re-run until it
   passes, then look at every page or slide yourself against the QA checklist (brand.md section 13).
6. **Hand over** the rendered files plus the source HTML or JSON, and say which fonts were used (brand or fallback).

## Fonts

Lorikeet uses PP Cirka (display) and ABC Ginto (text). They are licensed and are not in this skill.

- `python3 templates/lib/render.py fonts` shows whether they are installed. Templates name the brand fonts first and
  fall back automatically: Georgia for Cirka, Helvetica Neue / Helvetica / Arial for Ginto. Fallback output is correct
  output for anyone outside Lorikeet.
- **Not a Lorikeet employee? Always pass `--fallback-fonts`** to `render.py` and `social/render.py`, even when
  `render.py fonts` says the fonts are installed (a shared or agency machine may have them without a licence for you).
  Fallback numbers use lining figures (a local Times New Roman alias), so figures sit level.
- Lorikeet employees install the fonts from https://drive.google.com/drive/folders/1M47LZq8kPJuzj9urM0JFdCh_obkF45gx
  (opens with a lorikeetcx.ai Google account; brand.md section 6), or pass a local folder
  of the font files at render time with `--fontdir /path/to/fonts` (used only for that render; never copy the files
  into outputs, repos or zips). `--fallback-fonts` previews the outsider view.
- PDFs: Chrome embeds a subset of each font used, as every PDF does; that is how Lorikeet's published reports ship
  and is fine. What is never allowed is shipping the font files themselves (.otf, .woff2, zips) or @font-face data
  URLs in shared HTML.
- PNGs (social cards, slide PNGs) have no automated font check: outsiders rely on rendering with `--fallback-fonts`.
  `check.py --outsider` verifies PDFs only.
- Inter is for product UI only. Emails use web-safe fonts only.
