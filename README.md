# lorikeet-brand (Claude skill)

The Lorikeet brand system as an installable Claude skill. Use it to make on-brand Lorikeet material as custom-coded
output: HTML slide decks, A4 PDF one-pagers, reports and brochures, social cards, gradient grounds and email headers,
then check the result against the brand rules.

The same guidelines are published for people and agents at:

- Brand guidelines: https://www.lorikeetcx.ai/brand.md
- Design tokens: https://www.lorikeetcx.ai/brand/tokens.json and https://www.lorikeetcx.ai/brand/tokens.css
- Asset index: https://www.lorikeetcx.ai/brand/assets.json
- Press kit: https://www.lorikeetcx.ai/press-kit

## Install

Claude Code: copy the `lorikeet-brand/` folder into `~/.claude/skills/` (or a project's `.claude/skills/`).

Claude.ai: upload `lorikeet-brand-skill.zip` under Settings, Capabilities, Skills.

## What is inside

| Path | What |
|---|---|
| `lorikeet-brand/SKILL.md` | When to use the skill and the workflow |
| `lorikeet-brand/reference/` | `brand.md`, `tokens.json`, `tokens.css`, `assets.json` |
| `lorikeet-brand/templates/` | PDF, slides, brochure, social, gradient and email templates, plus `lib/render.py` |
| `lorikeet-brand/scripts/check.py` | Brand checker: palette, dashes, logo use, contrast, sizes, links |
| `lorikeet-brand/assets/` | Logos (SVG, PNG), gradient grounds and product UI stills. Full-size files and MP4 loops are listed in `reference/assets.json` |
| `lorikeet-brand-skill.zip` | The same folder, zipped |

No code? The self-contained starters (every image embedded, so they work offline and in sandboxes that block image downloads) are hosted as text: deck https://www.lorikeetcx.ai/brand/slides/starter-deck.txt, one-pager https://www.lorikeetcx.ai/brand/docs/starter-one-pager.txt, brochure https://www.lorikeetcx.ai/brand/docs/starter-brochure.txt. The same files are in `lorikeet-brand/templates/` (starter-deck.html, starter-one-pager.html, starter-brochure.html).

## Fonts

No font files are included, and none may be added. PP Cirka and ABC Ginto are licensed fonts. The templates use them
when they are installed and fall back to Georgia (for Cirka) and Helvetica or Arial (for Ginto) otherwise. Lorikeet
employees install the fonts from the shared Drive folder named in `brand.md`. Everyone else uses the fallbacks or buys
a licence from the foundries: [PP Cirka](https://pangrampangram.com/products/cirka), [ABC Ginto](https://abcdinamo.com/typefaces/ginto).

## Source

This repository is generated from Lorikeet's private brand source of truth. Changes are made there and rebuilt;
pull requests here are not merged. Questions: contact@lorikeetcx.ai.

## No code? Making slides in ChatGPT, Gemini or another chat assistant

Point the assistant at https://www.lorikeetcx.ai/brand.md (or the press kit). Its first section tells the assistant to build the deck as one HTML file from the hosted starter deck, https://www.lorikeetcx.ai/brand/slides/starter-deck.txt (also `lorikeet-brand/templates/slides/starter-deck.html` here), rather than with its own slide tool. Open the HTML in Chrome and print to PDF for a 16:9 deck.
