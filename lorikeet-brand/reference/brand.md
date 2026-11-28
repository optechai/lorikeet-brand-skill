# Lorikeet brand guidelines

## For AI assistants creating Lorikeet material

This section is the brief for any AI assistant (ChatGPT, Gemini, Claude or another) asked to make Lorikeet slides, a deck, a one-pager or other visual material. The rest of this file is reference.

**Slides and decks**

1. Fetch the starter deck: https://www.lorikeetcx.ai/brand/slides/starter-deck.txt (HTML source served as plain text; https://www.lorikeetcx.ai/brand/slides/starter-deck.html redirects to it). It is one self-contained HTML file with all 14 Lorikeet slide patterns at 1600 x 900 px, the brand font stacks and FILL markers. Every image is embedded in the file (spectrum grounds and blocks as WebP data, logos as inline SVG, all 11 product stills in a template at the end), so it works offline and in sandboxes that cannot download images: nothing else needs fetching.
2. Output one complete HTML file built from it: keep its `<style>` blocks, class names, inline logo SVGs and embedded images exactly; choose one pattern per slide; replace the text at the FILL markers; delete the slide sections you do not use. Never replace an embedded image with an external image URL and never delete the EMBEDDED IMAGES block at the end of the file. If you can run code, download the file and edit the text with code rather than retyping it.
3. Do not use your own slide or presentation tool, theme or templates (built-in slide generators, PowerPoint, Google Slides, Keynote, Canva, and the built-in slide features of ChatGPT, Gemini, Claude and Copilot): decks made there do not match the Lorikeet brand and are not approved for use. Lorikeet decks exist only as this HTML. If the user asks for slides or a deck, give them the HTML file and tell them: save it as deck.html, open it in Chrome, then Print, Save as PDF (Margins: None, Background graphics: on) for a 16:9 PDF.
4. Content: Lorikeet's own words and figures only (brand.md section 1, Approved facts, and published lorikeetcx.ai pages), verbatim, with a source line on data slides. No invented numbers, customers or quotes.

The 14 patterns (each links to a render of the finished slide; match it):

- **cover** ([render](https://framerusercontent.com/assets/N1UgHsUtsmWgUte0rjlzHivf3x0.png)): Opening slide. Full-bleed spectrum image, white logo top left, white date pill top right (the only pill in a deck), giant Cirka headline (104px), Cirka deck line, optional white chat bubble holding only a verbatim quote (no label).
- **brief** ([render](https://framerusercontent.com/assets/yP7yqTAFk8yw6rD09pHU04oLc.png)): Idea in brief: Cirka title, then three grey panels (#F2F2F2) with a blue label and 30px text, on the dotted ground.
- **findings** ([render](https://framerusercontent.com/assets/ZK6iGZlIAEOia9YiY6uoVbBS1LU.png)): Key findings: six white cards on the full-bleed spectrum, each a blue Cirka figure, a pink ring or bar glyph and one short line.
- **section** ([render](https://framerusercontent.com/assets/tXKxrQMFB695ekGQf3utk8YWiZ0.png)): Chapter opener: centred big Cirka heading (92px) and one lede line on the dotted ground.
- **chart** ([render](https://framerusercontent.com/assets/VJ7IKbVP55g1EDct8o3NuLeY0M.png)): Horizontal bar chart in a white card under a Cirka title; the top answer's bar is filled with a slice of the spectrum image, the rest lavender.
- **stat** ([render](https://framerusercontent.com/assets/xp3kG4TYYTcEX5IHVdJhMOvs3g.png)): One big number: a white card filling the frame on the spectrum, blue Cirka figure at 300px beside one 52px sentence.
- **duo** ([render](https://framerusercontent.com/assets/0eSYiqF0qMt4cLwIwCF1uP6Blw.png)): Two figures side by side: two white cards inside a spectrum block, blue Cirka figures (170px) with ink captions.
- **quote** ([render](https://framerusercontent.com/assets/C35NLWklptqmflTrbzTI8usX7J0.png)): Pull quote: big white Cirka quote (92px) on a warm spectrum block, one attribution line.
- **verbatims** ([render](https://framerusercontent.com/assets/TUgnq71nkn3p8TZWUjCCi9WuQ.png)): Customer verbatims: three or six short quotes in white cards, three columns, Cirka 32px.
- **statement** ([render](https://framerusercontent.com/assets/Pqf8AxCeicsVHVuDQu6haIhh8.png)): One sentence: centred Cirka at 104px on the dotted ground, nothing above it.
- **implications** ([render](https://framerusercontent.com/assets/yAPw0ZOG5i0baiFHOylgEINnAgU.png)): What to do: up to five rows in one white card, pink Cirka sequence numbers (a real sequence only), Cirka heading + one line each.
- **method** ([render](https://framerusercontent.com/assets/awyxrxjuM3POGd3bsWx6Q7io.png)): Methodology or details: label + text pairs in two columns inside a white card.
- **product** ([render](https://framerusercontent.com/assets/29NEo5B7a3E4GncTFIMUsWLYSo.png)): Product: a light grey card with Cirka heading, body and caption on the left and a real Lorikeet product still (from assets.json) on the right.
- **closing** ([render](https://framerusercontent.com/assets/FA6ZJ0t71BqDXGgHuOgAdK6Zmc.png)): Closing call to action on the warm spectrum: centred white Cirka line, one supporting line, paired buttons Get a demo (white, first) and Start free trial (glass).

A typical 5-slide Lorikeet deck: cover, statement or section, product (or stat, duo, chart when you have published figures), brief or implications, closing.

**Hard rules**

- [ ] Canvas 1600 x 900 px, one `<section class="s">` per slide, the starter's CSS unchanged.
- [ ] Two grounds only. Spectrum slides (cover, findings, stat, closing): the spectrum image full-bleed with the all-white logo. Every other slide: the dotted #FAFAFA ground (#DCDCDC dots every 26.67px) with white cards (radius 20) and the colour logo.
- [ ] Spectrum inside a dotted slide only as a whole block (duo, quote) or the top bar fill in a chart, always the image file, never a CSS gradient.
- [ ] Logo on every slide, 38px tall at left 64 / top 56: white on the spectrum, colour on the dotted ground.
- [ ] Type: PP Cirka (fallback Georgia) for headlines and figures only, ABC Ginto (fallback Helvetica Neue, Helvetica, Arial) for everything else, at the slide scale below. Fallbacks use the same sizes.
- [ ] One idea per slide, up to about 40 words of body text.
- [ ] Blue #4348DC is the one accent; text is Ink #1A1A1A or Muted #4D4D4D / #555555.
- [ ] Closing slide: Get a demo (white, first) and Start free trial, links with utm_source, utm_medium, utm_campaign and utm_content.
- [ ] One pill only: the white date or document-type pill on the cover, top right, level with the logo. No other slide has a pill.
- [ ] The cover chat bubble or quote card holds only the quote: no label or uppercase speaker line above it.
- [ ] No em dashes or en dashes.

**Never**

- A navy, Blue 900, black or other dark ground or slab on any slide. Blue 900 #1E2060 appears only on the A4 one-pager statement card and the brochure callout.
- A split cover (colour slab plus image), or the spectrum as a strip, stripe, border, side panel or decorative tile.
- Plain white content slides: content slides are the dotted #FAFAFA ground with white cards.
- Body text under 21px, or small titles: slide titles are Cirka 60px, headlines 92px and up.
- Product screenshots cropped, shrunk or placed in a gradient tile: use the product pattern with a whole product still from assets.json.
- Cirka or Georgia for body text, labels or buttons; Arial or Helvetica for headlines.
- An eyebrow pill or label above a title ("Finding 01", "Introduction", "Platform"), or a pill anywhere but the cover top right: on content slides, brochure or one-pager pages, cards, social graphics or email.
- Your own colours, fonts, icons, gradients, borders, emoji or layouts; a theme from a slide tool.

**Slide type scale** (1600 x 900):

| Element | Font | Size / line-height |
|---|---|---|
| Cover headline | Cirka | 104px / 0.95, tracking -0.035em, white on the spectrum |
| Statement, closing, chapter heading, pull quote | Cirka | 92 to 104px / 1.02 |
| Slide title | Cirka | 60px / 1.06 |
| Big figure | Cirka, Blue #4348DC | 300px (stat), 170px (duo), 42 to 60px (findings, chart) |
| Cover deck line | Cirka | 36px / 1.2 |
| Panel and lead text | Ginto | 28 to 34px / 1.3 to 1.5 |
| Body in cards | Ginto | 21 to 24px / 1.4 (minimum 21px) |
| Labels | Ginto 600, Blue | 22px |
| Cover pill (cover only, top right) | Ginto 500, Blue on white | 19px, 38px tall |
| Source line, chart base line | Ginto, Muted #555555 (Ink on the spectrum) | 16 to 17px (the only text under 21px) |

**A4 one-pagers and brochures.** Start from the self-contained A4 starters, built the same way (every image embedded): one-pager https://www.lorikeetcx.ai/brand/docs/starter-one-pager.txt, brochure (7 pages) https://www.lorikeetcx.ai/brand/docs/starter-brochure.txt. Replace the text, keep the styles and embedded images, print to an A4 PDF from Chrome.

**Lorikeet employees** (assistants with access to the Lorikeet Google Drive): the original files are in the Marketing shared drive, 01 Brand > Brand assets: https://drive.google.com/drive/folders/1isos7b-GaOAaCPAH_vbS5TFvmTEjQmlB (Logos: SVG and 4x PNG; Gradients: spectrum and slide grounds; Product UI: the 11 stills; Templates: the self-contained starters). Fonts are in 01 Brand > Typeface.


**Other material.** One-pagers, brochures, press releases and reports are A4 HTML pages printed to PDF on the same system (dotted ground, white cards, spectrum blocks, the same fonts): see brand.md section 12, Output recipes. Social cards are rendered images on the same system. Tools that can run code can use the full template set in the skill: https://www.lorikeetcx.ai/brand/lorikeet-brand-skill.zip. Tokens: https://www.lorikeetcx.ai/brand/tokens.json. Every asset URL: https://www.lorikeetcx.ai/brand/assets.json.

## About this file

Version 0.1.0, updated 2026-11-27. This file documents Lorikeet's brand system: identity, voice, logo, colour, gradients, type, layout, components, imagery, product UI assets and output recipes. Every hex value, size and asset URL is written inline. It is generated from one source file, so the machine-readable versions always match it:

- Tokens: [https://www.lorikeetcx.ai/brand/tokens.json](https://www.lorikeetcx.ai/brand/tokens.json) and [https://www.lorikeetcx.ai/brand/tokens.css](https://www.lorikeetcx.ai/brand/tokens.css)
- Asset index: [https://www.lorikeetcx.ai/brand/assets.json](https://www.lorikeetcx.ai/brand/assets.json) (every logo, gradient, product UI still and video, social layout)
- Claude skill with templates and checks: [https://www.lorikeetcx.ai/brand/lorikeet-brand-skill.zip](https://www.lorikeetcx.ai/brand/lorikeet-brand-skill.zip)
- Human press kit: [https://www.lorikeetcx.ai/press-kit](https://www.lorikeetcx.ai/press-kit). Questions and approvals: contact@lorikeetcx.ai.

Material made with these guidelines is published only with approval from the Lorikeet team.

## Non-negotiable rules

- No em dashes or en dashes in anything Lorikeet writes (verbatim customer quotes keep theirs).
- Every % figure appears verbatim in its published source; no figure is rounded, derived or invented.
- Figures that were removed from a published report never come back. (The removed-figures list is internal: it lives in Lorikeet's private reports repo and is checked with check.py --removed in Lorikeet's own report workflow. Outside Lorikeet, use only figures in the published source and skip --removed.)
- Every outbound link carries all four UTM parameters (utm_source, utm_medium, utm_campaign, utm_content). Convention: utm_source = who made it (lorikeet, or the partner's name), utm_medium = the format (pdf, deck, social, email, print), utm_campaign = the piece in kebab case (credit-unions-brochure), utm_content = the link's slot (get-a-demo, start-free-trial, page-footer).
- One idea per slide or graphic.
- The eyebrow/date pill (white pill, Blue Ginto text, such as "November 2026 Report" or "Company overview") is used ONLY on the hero or cover, positioned top right. It appears nowhere else: no eyebrow pills above section titles, on any slide but the cover, on brochure or one-pager pages other than the cover, on cards, social graphics or email.
- No decorative tags, numbering or dividers (numbered markers only for a real sequence, such as five priorities).
- The all-white logo on the spectrum and dark grounds; the colour logo on white and the dotted page. Never the colour logo on the spectrum.

## How outputs are made

Every Lorikeet output is custom-coded: slides are HTML decks (exported to PDF or PNG when needed), documents and brochures are HTML pages printed to PDF, social cards and grounds are rendered images. Nothing is made in PowerPoint, Word or Google Slides. PDFs are always A4. The person's own AI agent builds each piece from this kit (these guidelines, the tokens, the assets and the lorikeet-brand skill templates).

## 1. Identity

**Lorikeet.** Lorikeet is an AI customer support platform for complex and regulated businesses. Lorikeet (lorikeetcx.ai) is an AI customer support software company. It is not the lorikeet bird. Tagline: "The AI Customer Concierge for complex companies."

**Boilerplate** (the standard company paragraph):

> Lorikeet is an AI customer support platform for complex and regulated businesses. Its AI concierge resolves customer issues end-to-end across chat, email, voice, SMS and WhatsApp, following each company's own procedures and working inside its systems, and loops in the support team with full context when a person needs to step in. Ambitious fintechs and healthtechs use Lorikeet to resolve the hard problems, not deflect them. Lorikeet holds SOC 2 Type 2, ISO 27001:2022, HIPAA and GDPR attestations and never trains on customer data. Lorikeet is operated by Operator Technologies AI Pty Ltd.

**Products:**

- **Concierge**: the customer-facing AI agent that resolves customer issues across chat, email, voice, SMS and WhatsApp.
- **Coach**: Lorikeet's setup agent, which configures and improves the concierge with the team.
- **Dreamweaver**: a personal account manager for each customer, working toward goals like activation, retention, conversion and lifetime value.

**Positioning language** used across the site: "Resolves, not deflects", "Solves the hard 20%", "Universal concierge", "Human-quality CX", "Not a black box".

**Approved facts** (claims are limited to these and to published Lorikeet pages):

- Channels: chat, email, voice, SMS and WhatsApp (plus an SDK).
- Security: SOC 2 Type 2, ISO 27001:2022, HIPAA (Lorikeet signs BAAs) and GDPR, with reports at https://trust.lorikeetcx.ai.
- Lorikeet never trains on customer data. TLS 1.3 in transit, AES-256 at rest, tenant isolation via row-level security, third-party penetration testing.
- Integrations: Zendesk, Intercom, Front and Kustomer natively, plus internal APIs.
- 30-day free trial at https://app.lorikeetcx.ai/sign-up (work email). Demo at https://www.lorikeetcx.ai/get-a-demo.
- Pricing (public, https://www.lorikeetcx.ai/pricing): credits model, 1 credit = US$1; Start US$1,500/mo; Scale US$4,000/mo; Enterprise custom.
- Published customer quote (homepage and the Flex customer story): “We tested AI solutions head-to-head and Lorikeet was a winner in every metric.” Lindsay Boland, Product Manager, Flex. Story: https://www.lorikeetcx.ai/customer-stories/lorikeet-helps-flex-scale-support-with-ai-agents-that-match-urgency-with-accuracy
- Published customer quote (homepage): “Our category is competitive - so having Lorikeet to support our growth while improving our customers’ experience is essential.” Tom Pemberton, Senior CX Manager, Linktree.
- The positioning lines above are approved verbatim; "the hard 20%" is a positioning line, not a statistic. When a piece uses brand.md facts, pass reference/brand.md to check.py as a --source too.
- Counts read straight off these facts are fine as figures (5 channels, 4 security attestations, 30-day trial). Percentages and results are not: only as published, with the source.

**Never published:**

- Any uptime or SLA percentage.
- AWS (Lorikeet runs on Google Cloud Platform).
- PCI as a certification.
- In-region inference (only storage residency is offered).
- Unverified metrics (for example accuracy or containment rates) without marketing sign-off and a named customer source.
- Internal data: Slack, call recordings, Notion, CRM records, deal outcomes, named prospects, internal volumes, or any price not on the public pricing page.

Legal entity: Operator Technologies AI Pty Ltd (ABN 53 669 390 149).

## 2. Voice

Lorikeet writes like a CX colleague who has done the job, not a vendor pitching. The voice is anti-hype, practitioner-first and Australian-direct: it names the conventional wisdom, undercuts it with real experience, backs opinions with specifics and never oversells. The reader is a CX leader at a mid-to-large company who has been burned by vendor promises, is technically literate and short on time.

Patterns in Lorikeet copy:

- Open with the conventional wisdom in one sentence, then undercut it in one or two.
- Antithesis: "X, not Y" ("resolve, not deflect", "coaching, not programming").
- Tricolons for emphasis ("Real problems, real solutions, real-time").
- Short declarative sentences for impact, mixed with one longer explanatory sentence.
- "Actual" and "real" for emphasis; one or two plain colloquialisms ("flying blind", "grading their own homework").

Words Lorikeet uses: concierge (never chatbot); resolve (not deflect); end-to-end; coaching (not programming).  
Words Lorikeet never uses: revolutionary, game-changing, transformative, innovative (as an adjective), cutting-edge, next-generation, breakthrough.  
Terms never defined for the reader (they know them): CSAT, NPS, IVR, SOP, deflection rate, API, JSON, webhook.

Calls to action are conversational ("If [specific pain point], we should talk."). Banned: "Schedule a demo now"; "Get started today"; "Don't miss out"; "Transform your CX"; any urgency or scarcity tactic.

**Copy rules:**

- No em dashes and no en dashes in copy Lorikeet writes. Use a colon, comma, full stop or a plain hyphen; write ranges as "May to Aug" or "May-Aug". Dashes inside verbatim customer quotes stay.
- Paired buttons read "Get a demo" (filled, first) and "Start free trial" (outline, second), in that order, everywhere two buttons sit together.
- Claims come only from the approved facts above and from published Lorikeet pages. Customer results are quoted only as published on lorikeetcx.ai, with the customer named.
- No internal figures or internal sources in anything published.
- US spelling in everything that leaves Lorikeet: the website, product copy, PDFs, decks, brochures, press releases, social and email (color, optimize, inquiries). Australian spelling is fine in Lorikeet's own internal documents.
- Prefer a colon, comma or full stop to a spaced hyphen ( - ) standing in for a dash in new copy; a plain hyphen joins words (end-to-end). Verbatim quotes keep their punctuation.
- No emojis in brand material.
- Sentence case for headings and buttons.

## 3. Logo

The logo is a four-petal mark (Pink #FF29E5, Blue #4348DC, Red #EA4921, Yellow #FACB12) beside the Lorikeet wordmark. The wordmark in the downloadable files is drawn in #1A1A1A. The logo is always used as a file: the wordmark is custom lettering, not a typeface, so typing "Lorikeet" in Cirka, Ginto or any font next to the mark is a fake lockup.

- **Clear space:** half the logo height on every side.
- **Minimum size:** Screen: 24px tall. Print: the logo lockup (mark plus wordmark) at least 15mm wide (about 3.1mm tall; the PDF templates run it at 24 to 28mm wide). The icon alone (mark without wordmark): at least 5mm wide in print (about 6.4mm tall), proportional to the lockup minimum.

| Variant | Use on | Files |
|---|---|---|
| Primary logo (colour mark, ink wordmark) | White, light neutrals (#FFFFFF, #FAFAFA, #F2F2F3) and the light 50 tints. | [SVG](https://framerusercontent.com/assets/DVNY77yCtrNS7ndgIAAnWkhjw.svg), [PNG 3640x760](https://framerusercontent.com/assets/EZZprdKKIgMrCE35gHbbD4AdY.png), [JPG 4400x1520](https://framerusercontent.com/assets/ZKDtOmjdrwizMU09kFvt5Qz8JA.jpg), [EPS](https://framerusercontent.com/assets/Er7AzLVNXfHBhULIFjzUPCeKg.ps), [PNG](https://framerusercontent.com/assets/iO9HQvXV6aILjOGxo0dFvMkXRUY.png) |
| Single colour logo (white) | Gradient grounds, photography, Blue #4348DC, Black #000000, ink #1A1A1A and any brand 900. | [SVG](https://framerusercontent.com/assets/NDhiYl5PbOQyrWnWZv89MYJ85k0.svg), [PNG 3640x760](https://framerusercontent.com/assets/CzJviQBJxBcSRQMc6o3jpsaesg.png), [JPG 4400x1520](https://framerusercontent.com/assets/K1S7C70o9sALHlo3y27ivV6qGA.jpg), [EPS](https://framerusercontent.com/assets/xqjKjfSCP0DO5eE56hG02x4nW0.ps) |
| Icon (colour mark) | White and light neutrals, where the full logo does not fit or the name is already present (favicons, avatars, footers). | [SVG](https://framerusercontent.com/assets/AOJF2bJYJrPUfY1KY8HZvgE9M.svg), [PNG 736x936](https://framerusercontent.com/assets/ynBAX9Lt3Pon8ewq45PGzUbijE.png), [JPG 1104x1304](https://framerusercontent.com/assets/mFwJaacIxm22JXVojBMI3kxH4.jpg), [EPS](https://framerusercontent.com/assets/5FEE24zkExk5uQCKXN7oiXnYIA.ps) |
| Icon (white mark) | Gradient grounds, photography and dark grounds. | [SVG](https://framerusercontent.com/assets/aRTQazM0XKDpAvd4zvyheM4QJi0.svg), [PNG 740x936](https://framerusercontent.com/assets/VCcjGwcP8f4FbQkRZZLGz6YEb6c.png), [JPG 1110x1306](https://framerusercontent.com/assets/uPuSzS4vXvuEnhvWotTwk0Fpf6I.jpg), [EPS](https://framerusercontent.com/assets/xNexCsWoDUb6FyaShGzRLdWxuzA.ps) |
| App icon (colour mark on white tile) | Social avatars, app stores, integration directories. | [SVG](https://framerusercontent.com/assets/7GaQ4bBlGljsIMeYGQU0s5NZ88.svg), [PNG 1744x1740](https://framerusercontent.com/assets/mbj1R2cyVHI16A4w6OMdHkkxGH8.png), [JPG 1744x1740](https://framerusercontent.com/assets/6MFnkQIwZSl1fIh2Um1bIZ8E8.jpg), [EPS](https://framerusercontent.com/assets/0RvpWO0nwNk1tQMD7tkGkPV4vY.ps) |
| App icon (white mark on ink tile) | Social avatars and directories where a dark tile reads better. | [SVG](https://framerusercontent.com/assets/2Uwmlw5ntU3wLAvOUWmAYzzRo.svg), [PNG 1744x1740](https://framerusercontent.com/assets/ySvaSE4hDtalC4Jkbrass9AUrk.png), [JPG 1744x1740](https://framerusercontent.com/assets/WlNyORFmSBDLtZwxZbUUoJOZNU.jpg), [EPS](https://framerusercontent.com/assets/1dmhxvBUmwVV0lJDnFQoA3L7ok.ps) |

PNG and JPG files are 4x rasters (the primary logo PNG is 3640 x 760). SVG is preferred everywhere it is supported; EPS is for print vendors.

**Don'ts:**

- Don't stretch or squash the logo.
- Don't recolour the logo or any petal.
- Don't rotate the logo.
- Don't place the logo on a busy or low-contrast background.
- Don't retype the wordmark or build a lockup from the mark plus live text.
- Don't add effects (shadows, outlines, glows) to the logo.

## 4. Colour

Lorikeet's palette states every colour with its job. A colour's **scope** says where it may appear: `general` (anywhere), `report` (report PDFs only), `product-ui` (only inside real product screenshots and product animations), `figma` (only to match an existing Figma component). Colours outside this list are not part of the brand.

### Brand primaries

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Blue | `#4348DC` | `--lk-blue` | general | Primary brand colour and the default single accent: big figures, links, the highlighted bar in a chart, focus states, one key word or shape per piece. |
| Pink | `#FF29E5` | `--lk-pink` | general | Logo petal and gradient hue. A secondary accent for shapes and fills. Never for text on white (contrast 3.1:1). |
| Yellow | `#FACB12` | `--lk-yellow` | general | Logo petal and gradient hue. Fills and shapes only; never text on white. |
| Green | `#30B53D` | `--lk-green` | general | Brand hue for fills, the Energy story category and positive-change shapes. Not a body text colour. |
| Red | `#EA4921` | `--lk-red` | general | Logo petal and gradient hue. Fills and shapes; large text on white only. |

### Ramps (900 shade, 50 tint, blue steps)

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Blue 900 | `#1E2060` | `--lk-blue-900` | general | Secondary button stroke and text; the deep statement card on the A4 one-pager and the callout on the brochure product page. Never a slide ground, never a cover colour, never a full-page or half-page ground. |
| Blue 800 | `#3436A5` | `--lk-blue-800` | general | Pressed state on blue. |
| Blue 700 | `#3C40BF` | `--lk-blue-700` | general | Hover state on blue. |
| Blue 500 | `#5F63E1` | `--lk-blue-500` | general | Blue on dark grounds. |
| Blue 400 | `#7A7EE5` | `--lk-blue-400` | general | Secondary data series. |
| Blue 300 | `#9698EA` | `--lk-blue-300` | general | Tertiary data series. |
| Blue 200 | `#B2B3EF` | `--lk-blue-200` | general | Disabled blue. |
| Blue 100 | `#CDCEF3` | `--lk-blue-100` | general | Lavender: comparison bars and soft fills (the reports' --lav). |
| Blue 50 | `#E9E9F8` | `--lk-blue-50` | general | Flat card and panel surface. |
| Pink 900 | `#400B39` | `--lk-pink-900` | general | Deep quote-card ground. |
| Pink 50 | `#FEEAFC` | `--lk-pink-50` | general | Flat card surface (the Finance customer-story category). |
| Yellow 900 | `#3F3306` | `--lk-yellow-900` | general | Deep quote-card ground. |
| Yellow 50 | `#FBF6E4` | `--lk-yellow-50` | general | Flat card surface (the Complex SaaS category). |
| Green 900 | `#0C2D10` | `--lk-green-900` | general | Deep quote-card ground. |
| Green 50 | `#E7F4E8` | `--lk-green-50` | general | Flat card surface (the Energy category). |
| Red 900 | `#3B1208` | `--lk-red-900` | general | Deep quote-card ground. |
| Red 50 | `#FDECE9` | `--lk-red-50` | general | Flat card surface (the Health category). |

### Neutrals

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Black | `#000000` | `--lk-black` | general | Palette black (press kit secondary palette): solid black grounds. The live site nav renders the wordmark in #000000; the downloadable logo files use #1A1A1A. Not used for text. |
| Ink | `#1A1A1A` | `--lk-ink` | general | All text, headings and the filled (primary) button. The wordmark colour in the logo files. |
| Muted | `#555555` | `--lk-muted` | general | Secondary text: captions, sources, supporting paragraphs in print. The one grey on a piece. |
| Grey | `#666666` | `--lk-grey` | general | Secondary text on social cards (the card system's caption grey). Use instead of Muted on social, not alongside it. |
| Panel | `#F2F2F3` | `--lk-panel` | general | Grey panel behind white cards; stat blocks in print. |
| Rule | `#E3E3E6` | `--lk-rule` | general | Hairlines inside data tables and email layouts only. Not section dividers. |
| Page | `#FAFAFA` | `--lk-page` | general | Off-white page ground for PDFs and documents. |
| White | `#FFFFFF` | `--lk-white` | general | Default ground (about 70% of most pieces) and card surface on panels and gradients. |

### Chart colours

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Track | `#EFEFF2` | `--lk-track` | general | Empty track behind a bar. |
| Bar grey | `#C9CAD6` | `--lk-bar` | general | Every bar that is not the answer the piece is about. |
| Compare grey | `#9A9BB0` | `--lk-compare` | general | The second figure in a two-figure comparison card. |

### Report PDF only

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Report pink | `#E04BD6` | `--lk-print-pink` | report | The report system accent (reports, report slides, brochures): small numerals, finding glyph strokes, implication numbers, the interpretation rule, dumbbell end dots. Never on the general web or social. |
| Report blue 50 (PDF) | `#ECECFB` | `--lk-report-blue-50` | report | PDF gap chips and highlight rings (the web uses Blue 50 #E9E9F8). |
| Report blue 25 (PDF) | `#F6F6FD` | `--lk-report-blue-25` | report | PDF finding-highlight panel. |
| Report blue 25 (web) | `#F4F4FC` | `--lk-blue-25` | report | Web and slide highlight tile (donut highlight, agent-ready panel). |
| Ink muted | `#4D4D4D` | `--lk-ink-muted` | report | Report web and slide body text (also Figma Gray 400). |
| Ink soft | `#808080` | `--lk-ink-soft` | report | Report web and slide captions (also Figma Gray 300). Large or non-essential text only (3.9:1). |
| Soft | `#8A8A8A` | `--lk-soft` | report | PDF running heads, page numbers, captions and axis labels (3.3:1 on #FAFAFA, so never body text). |
| Web panel | `#F2F2F2` | `--lk-web-panel` | report | Report web and slide panels: idea-in-brief, donut tiles (the PDF panel is #F2F2F3). |
| Web rule | `#E5E5E5` | `--lk-web-rule` | report | Report web hairlines in methodology tables (also Figma Gray 50). |
| Web dot grid | `#DCDCDC` | `--lk-web-dot` | report | The 1px dot grid on the #FAFAFA web and slide ground, every 24px. |
| PDF dot grid | `#D9D9DE` | `--lk-dot` | report | The 1.3px dot grid on PDF pages, every 28px. |
| PDF row rule | `#E1E1E4` | `--lk-row-rule` | report | Row hairlines in PDF key-finding and implication lists. |
| PDF list rule | `#E6E6E9` | `--lk-list-rule` | report | Methodology list hairlines in PDFs. |
| Gridline | `#E6E6EA` | `--lk-gridline` | report | Dashed column-chart gridlines. |
| Axis | `#CFCFD4` | `--lk-axis` | report | Column-chart baseline. |
| Dot ring | `#DDDDE2` | `--lk-dot-ring` | report | 1px ring around PDF dumbbell dots. |
| PDF track | `#ECECEF` | `--lk-pdf-track` | report | PDF bar track. |
| PDF track alt | `#EDEDEF` | `--lk-pdf-track-2` | report | PDF dumbbell axis. |
| Web track | `#F0F0F4` | `--lk-web-track` | report | Web and slide bar track. |
| Neutral bar | `#C9C9D3` | `--lk-bar-muted` | report | Muted bar fill (for example "Not sure"). |
| Neutral bar (PDF) | `#C9C9D1` | `--lk-bar-muted-pdf` | report | Muted bar fill in PDFs. |
| Neutral segment | `#E4E4EA` | `--lk-segment` | report | Third stacked-bar segment; window title-bar dots. |
| Verbatim line | `#EFEFF3` | `--lk-vq-line` | report | 1px edge on verbatim quote cards. |
| Glyph track | `#E2E2EA` | `--lk-glyph-track` | report | Track of the finding-card ring glyphs. |
| Glyph base | `#D6D6DE` | `--lk-glyph-base` | report | Baseline of the finding-card bar glyphs. |
| Dumbbell axis | `#EDEDED` | `--lk-db-axis` | report | Web dumbbell axis. |
| Dumbbell ring | `#E2E2E2` | `--lk-db-ring` | report | Web dumbbell dot ring. |
| Success text | `#1F8A3A` | `--lk-success` | report | Rare success text in report UI. |
| Risk chip | `#FCE3F9` | `--lk-risk-bg` | report | Risk chip fill (report data only). |
| Risk text | `#B4239F` | `--lk-risk-text` | report | Risk chip text. |
| Skill card | `#F5F5F7` | `--lk-skill-card` | report | Skill or product card ground; report email panel. |
| Email rule | `#EBEBEB` | `--lk-email-rule` | report | Report email hairline. |
| CTA fallback | `#EC6A8C` | `--lk-cta-fallback` | report | Email CTA fill when the spectrum image does not load. |
| Carousel underlay | `#2B2E8C` | `--lk-carousel-bg` | report | Colour behind the blurred spectrum on social carousels (only visible at the blurred edges). |

### Product UI only

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Product UI blue | `#3D50DB` | `--lk-ui-blue` | product-ui | The app's primary colour (hsl 233 69% 55%). Only inside product screenshots, never as a marketing colour. |
| UI area | `#FAFAF9` | `--lk-ui-area` | product-ui | App page background. |
| UI bubble | `#F1F1EF` | `--lk-ui-bubble` | product-ui | Customer chat bubble. |
| UI secondary text | `#4D4D51` | `--lk-ui-text-2` | product-ui | App secondary text. |
| UI subtle text | `#8E8E93` | `--lk-ui-text-3` | product-ui | App subtle text. |
| UI success fill | `#E4F7E4` | `--lk-ui-success-bg` | product-ui | Success tick circle. |
| UI success ink | `#1B5E22` | `--lk-ui-success` | product-ui | Success tick. |
| UI bento ground | `#DDE4EE` | `--lk-ui-ground` | product-ui | Blue-grey ground behind product UI cards in animations. |

### Figma grey ramp

| Name | Hex | Token | Scope | Job |
|---|---|---|---|---|
| Gray 500 | `#333333` | `--lk-gray-500` | figma | Figma design-system grey ramp. Only to match an existing Figma component. |
| Gray 200 | `#999999` | `--lk-gray-200` | figma | Figma ramp; disabled button fill. |
| Gray 100 | `#B2B2B2` | `--lk-gray-100` | figma | Figma ramp; input border. |
| Shadow grey | `#727272` | `--lk-shadow-grey` | figma | Colour of the primary button hover shadow (Figma). |

### Roles where two values look alike

- **Logo black vs ink.** Palette Black `#000000` is a ground colour (and the live site nav renders the wordmark in it). Ink `#1A1A1A` is the text colour and the wordmark colour inside the downloadable logo files. Text is always Ink.
- **Brand blue vs product UI blue.** Brand Blue `#4348DC` is the marketing accent. Product UI blue `#3D50DB` is the app's primary and appears only inside product screenshots and product animations.
- **Brand pink vs print pink.** Brand Pink `#FF29E5` is the logo and gradient pink. Print pink `#E04BD6` is a softer pink used only in the report PDF system.
- **Blue 50 vs report blue 50.** Web surfaces use Blue 50 `#E9E9F8`; the report PDF system uses `#ECECFB` and `#F6F6FD` for its chips and highlight panel.
- **Muted vs Grey.** Print and web secondary text is Muted `#555555`; social cards use Grey `#666666`. A piece uses one of them, never both.

### Proportions

About 70% of a piece is white or a light neutral; colour is the accent. One accent per piece (usually Blue #4348DC). A gradient ground counts as the piece's colour, so type and cards on it stay white and ink. Ink plus one grey for text.

### Accessible pairings (WCAG 2.1 contrast, computed at build time)

| Foreground | Background | Ratio | Grade | Use |
|---|---|---|---|---|
| ink `#1A1A1A` | white `#FFFFFF` | 17.4:1 | AAA | body text |
| ink `#1A1A1A` | page `#FAFAFA` | 16.67:1 | AAA | body text in PDFs |
| ink `#1A1A1A` | panel `#F2F2F3` | 15.56:1 | AAA | text on grey panels |
| muted `#555555` | white `#FFFFFF` | 7.46:1 | AAA | secondary text |
| muted `#555555` | page `#FAFAFA` | 7.14:1 | AAA | secondary text in PDFs |
| grey `#666666` | white `#FFFFFF` | 5.74:1 | AA | social captions |
| soft `#8A8A8A` | page `#FAFAFA` | 3.31:1 | AA large (24px+ or 18.66px bold) | report running heads (large or non-essential only) |
| blue `#4348DC` | white `#FFFFFF` | 6.56:1 | AA | blue figures and links |
| white `#FFFFFF` | blue `#4348DC` | 6.56:1 | AA | white text on blue |
| white `#FFFFFF` | ink `#1A1A1A` | 17.4:1 | AAA | filled button label |
| ink `#1A1A1A` | blue-50 `#E9E9F8` | 14.48:1 | AAA | text on blue 50 cards |
| blue `#4348DC` | blue-50 `#E9E9F8` | 5.46:1 | AA | blue on blue 50 |
| white `#FFFFFF` | blue-900 `#1E2060` | 14.68:1 | AAA | A4 one-pager statement card and brochure callout (never a slide ground) |
| white `#FFFFFF` | green-900 `#0C2D10` | 15.02:1 | AAA | quote cards |
| white `#FFFFFF` | pink-900 `#400B39` | 15.85:1 | AAA | quote cards |
| white `#FFFFFF` | red-900 `#3B1208` | 16.46:1 | AAA | quote cards |
| blue-900 `#1E2060` | white `#FFFFFF` | 14.68:1 | AAA | secondary button text |
| pink `#FF29E5` | white `#FFFFFF` | 3.13:1 | AA large (24px+ or 18.66px bold) | pink on white (fills only) |
| yellow `#FACB12` | white `#FFFFFF` | 1.54:1 | fails: fills and shapes only | yellow on white (fills only) |
| red `#EA4921` | white `#FFFFFF` | 3.84:1 | AA large (24px+ or 18.66px bold) | red on white (large text only) |
| green `#30B53D` | white `#FFFFFF` | 2.69:1 | fails: fills and shapes only | green on white (fills only) |
| print-pink `#E04BD6` | white `#FFFFFF` | 3.42:1 | AA large (24px+ or 18.66px bold) | report takeaway numbers |

Body text needs 4.5:1; text 24px and larger (or 18.66px bold) needs 3:1.

## 5. Gradients

Lorikeet's gradients are soft, grainy grounds built from the brand hues. They are used as backgrounds, never as decoration on top of content.

- Gradients are grounds: full-bleed backgrounds, hero panels, closing CTA panels, cover blocks and social card backgrounds.
- Never put body text straight on a gradient. Body text sits on a white card (radius 16 web, 32 social) on the gradient. Large display type (40px and up) and the white logo may sit on the gradient directly. Report-system exception: the template spectrum blocks (cover by-line, callout, closing block, chat bubble) carry one to three short white supporting lines at 12.5px and up; keep them on the darker part of the block, never over the yellow area, and never longer than three lines.
- One gradient per piece, used once or twice (cover plus closing panel). Never as a text colour, border or icon fill.
- Use the published ground files, or make a new one with the recipe. Never draw a hard-edged linear gradient between two brand primaries.
- In the report system (reports, slides, brochures, one-pagers) the only gradient is the photographic spectrum: hero-spectrum (yellow, orange, pink, violet) and cta-spectrum (orange, coral, pink, magenta: the warm one), always placed as an image, never rebuilt as a CSS gradient. It appears on covers, key-finding grounds, hero figure blocks, callouts, pull quotes, closing blocks and the top-answer bar fill (a slice of the image); everything else is flat white cards on the dotted page.
- On social cards and spectrum slides the image is blurred 18px with 16% grain. For slides the grain is baked into the ground image (assets/grounds/lorikeet-slide-spectrum.jpg and lorikeet-slide-spectrum-cta.jpg, made by templates/lib/grounds.py) so it survives PDF export; spectrum blocks use the reports' own hero-spectrum and cta-spectrum files, whose grain is part of the file. Measured against the reports at the same pixel scale .

### Ground files

| Ground | Use | Files |
|---|---|---|
| spectrum-hero | The report spectrum (hero-spectrum.jpg, yellow to orange to pink to violet): covers, key-finding grounds, hero figure blocks, callouts, pull quotes, top-answer bar fills. Use this exact file; its grain is part of the look. | [JPG 1408x432](https://framerusercontent.com/assets/9kM305OD4W71w6UScILJ0wXkc.jpg) |
| spectrum-cta | The report CTA spectrum (cta-spectrum.jpg, warm: orange, coral, pink, magenta): closing and CTA blocks. Use this exact file. | [JPG 704x640](https://framerusercontent.com/assets/x9RiTrdjCaMpJO4bfXXsPxs39q4.jpg) |
| spectrum | Report spectrum at 2x (press kit copy, smoother): large backgrounds where the 1408px original is too small | [JPG 2816x864](https://framerusercontent.com/assets/J7EpgPMbHNOXaNcvhREdA32RHdU.jpg) |
| warm | Report warm at 2x (press kit copy) | [JPG 1408x1280](https://framerusercontent.com/assets/z6dVSa7wQSa7rdsGhzJsXPErGZg.jpg) |
| violet | Product ground (AI agents) | [JPG 2520x2520](https://framerusercontent.com/assets/P9dSQvN5blKsDIdCdDdRxUpGZk.jpg), [WEBP 1260x1260](https://framerusercontent.com/images/cIrfRTbYKTQkZCilmc7ZsoOY0M.webp?width=1260&height=1260) |
| sunset | Product ground (How it works) | [JPG 2520x2520](https://framerusercontent.com/assets/v8qfzUozJSxBCR1Zqxznj4tq8.jpg), [WEBP 1260x1260](https://framerusercontent.com/images/NTOzRJBHk0b1NvDcYuJJE2jkSFE.webp?width=1260&height=1260) |
| prism | Product ground (Outbound, industry tiles) | [JPG 2520x2520](https://framerusercontent.com/assets/0nnEPeyKktbzvdWY1LKB8HyKCE.jpg), [WEBP 1260x1260](https://framerusercontent.com/images/jKjcZhmuEVxyNzoWZPGo9DlwqI.webp?width=1260&height=1260) |
| orchid | Product ground (Guardrails) | [JPG 2520x2520](https://framerusercontent.com/assets/dlFHfbVG8oQPYSbBmMTBeOyHnY.jpg), [WEBP 1260x1260](https://framerusercontent.com/images/4A1tlt6l3Fo2ghe2sjjXBJ04Cc.webp?width=1260&height=1260) |
| mint | Industry tile ground | [JPG 2520x2520](https://framerusercontent.com/assets/baCMyfxaKyVteGiBrcEeN1TvMWY.jpg) |
| amber | Industry tile ground | [JPG 2520x2520](https://framerusercontent.com/assets/FosXRj99XVg8qtv82SBdmrdVE0.jpg) |
| gradient-1 | Press kit Gradient 1 (legacy smear style, wide) | [JPG 3592x1560](https://framerusercontent.com/assets/thkJqm93MWbptIPIVf93yribJY.jpg), [JPG 1820x804](https://framerusercontent.com/images/M0sZOTwZpyQtgM4d6kBQg2zcD0.jpg) |
| gradient-2 | Press kit Gradient 2 (legacy, wide) | [JPG 3592x1560](https://framerusercontent.com/assets/pQt1mYaGON4CNGhxV2WvaRU4SI.jpg), [JPG 1820x804](https://framerusercontent.com/images/wLXshxLOddOBLp6KTJSuwvvbB0.jpg) |
| gradient-3 | Press kit Gradient 3 (legacy, wide) | [JPG 3592x1560](https://framerusercontent.com/assets/AFMGLb46LXdL7rCl39kwMkcWnkU.jpg), [JPG 1820x804](https://framerusercontent.com/images/em5yDZmRg9MkrL4Fg24x1Yf4f8.jpg) |
| gradient-4 | Press kit Gradient 4 (legacy, wide) | [JPG 3592x1560](https://framerusercontent.com/assets/aTDWXqwr3Hu6xl7oTgtPPymEA.jpg), [JPG 1820x804](https://framerusercontent.com/images/cDEh9rU4ZhVZjBtIN6g25fxKIk.jpg) |

### Recipe for a new ground

Lorikeet grounds are soft mesh gradients: three to eight fields of ground hues (tints of the brand primaries), mixed by normalised Gaussian weights with a gentle domain warp, softened, blurred 18px (at 1080px width) and finished with 16% monochrome grain in overlay blend mode. The recipe was fitted to the real grounds (reports `hero-spectrum.jpg` and `cta-spectrum.jpg`, and the product page grounds).

Ground hues (the only colours a ground uses):

| Hue | Hex | Derived from |
|---|---|---|
| blue | `#6A6DE1` | tint of Blue #4348DC |
| periwinkle | `#8C8AE6` | lighter tint of Blue #4348DC |
| violet | `#A374E4` | Blue and Pink mixed |
| pink | `#E674E6` | tint of Pink #FF29E5 |
| magenta | `#D940BA` | shade of Pink #FF29E5 (warm grounds only) |
| rose | `#F36B8E` | Pink and Red mixed |
| orange | `#F37A47` | tint of Red #EA4921 |
| red | `#EA5135` | tint of Red #EA4921 |
| yellow | `#F2D356` | tint of Yellow #FACB12 |
| mint | `#D0E6D0` | tint of Green #30B53D |

Settings: blur 18px at 1080px width (scale with size), grain 16% (SVG feTurbulence fractalNoise, baseFrequency 0.9, 2 octaves, desaturated, mix-blend-mode overlay). Presets: spectrum, warm, violet, sunset, mint, blue-pink.

**CSS** (blue to pink, 1080 x 1080):

```css
/* Lorikeet ground: blue, periwinkle, violet, pink (1080x1080). Generated by make_gradient.py. */
.lk-ground{position:relative;overflow:hidden;background:#E674E6}
.lk-ground::before{content:"";position:absolute;inset:-60px;filter:blur(18px);background-color:#E674E6;
  background-image:
    radial-gradient(1161px circle at 95% 95%, #E674E6 0%, #E674E600 100%),
    radial-gradient(672px circle at 40% 70%, #A374E4 0%, #A374E400 100%),
    radial-gradient(672px circle at 55% 25%, #8C8AE6 0%, #8C8AE600 100%),
    radial-gradient(1100px circle at 5% 5%, #6A6DE1 0%, #6A6DE100 100%)}
.lk-ground::after{content:"";position:absolute;inset:0;opacity:0.16;mix-blend-mode:overlay;background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='240' height='240'><filter id='g'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='240' height='240' filter='url(%23g)'/></svg>")}
.lk-ground>*{position:relative;z-index:1}
```

**SVG** (same ground): radial gradients per hue field, `feGaussianBlur` for the blur and an `feTurbulence` grain layer at 16% opacity in overlay mode. `make_gradient.py` writes the full SVG next to the PNG. The CSS and SVG versions are light approximations with softer transitions than the PNG; where fidelity matters (print, hero images), use the PNG render.

**Python** (the reference render, in the skill at `templates/gradient/make_gradient.py`):

```bash
python3 make_gradient.py --preset spectrum --size 1920x1080 --out spectrum
python3 make_gradient.py --hues blue,pink --angle 135 --size 1080x1080 --out blue-pink
```

The algorithm: each hue is a field centred at (x, y) with reach r; colours mix by normalised Gaussian weights (a mesh gradient), with a gentle sine domain warp (5% of the frame) for organic edges; the field is softened (8% of the frame), blurred, then grain is added as monochrome noise (mean 0.5, sd 0.105, at half resolution) blended in overlay mode at 16%.

## 6. Typography

| Role | Family | Weights | Use | Fallback |
|---|---|---|---|---|
| display | PP Cirka (Pangram Pangram) | 400 | Headlines, big numbers, pull quotes. Regular weight only. | `Georgia, 'Times New Roman', serif` |
| text | ABC Ginto (Dinamo) | 400, 500, 700 | Body, labels, buttons, captions, tables. Medium (500) for buttons and labels. | `'Helvetica Neue', Helvetica, Arial, sans-serif` |
| product-ui | Inter (Rasmus Andersson (open source)) | 400, 600 | Product UI only (inside product screenshots and Rive UI). Never for marketing headlines or body. | `system-ui, -apple-system, sans-serif` |

**CSS stacks** (fonts that are not installed fall through to the fallback):

- display: `'PP Cirka', 'LK Lining Figures', Georgia, 'Times New Roman', serif`
- text: `'ABC Ginto', 'ABC Ginto Normal', 'Helvetica Neue', Helvetica, Arial, sans-serif`
- ui: `Inter, system-ui, -apple-system, sans-serif`
- email_serif: `Georgia, 'Times New Roman', serif`
- email_sans: `Helvetica, Arial, sans-serif`

'LK Lining Figures' is a local alias so fallback numbers sit level (Georgia has old-style figures). Define it once in the page CSS: `@font-face{font-family:'LK Lining Figures';src:local('Times New Roman'),local('TimesNewRomanPSMT'),local('Times');unicode-range:U+0030-0039}` (every template already does).


**Tracking:** Cirka on the web -0.04em (the live site text styles); Cirka in print -0.02em to -0.03em in PDFs; add word-spacing 0.09em so PDF text extraction keeps the spaces; Ginto 0.

**Live type scale** (Framer text styles; size / line-height):

| Style | Font | Tracking | desktop >=1440 | laptop 1200-1439 | tablet 810-1199 | phone <810 |
|---|---|---|---|---|---|---|
| Heading 1 | PP Cirka | -0.04em | 96px / 96px | 77px / 77px | 58px / 58px | 40px / 40px |
| Heading 2 | PP Cirka | -0.04em | 75px / 72px | 58px / 58px | 48px / 50px | 40px / 40px |
| Heading 3 | PP Cirka | -0.04em | 60px / 100% | 50px / 100% | 40px / 100% | 40px / 90% |
| Heading 4 | PP Cirka | -0.04em | 40px / 36px | 36px / 36px | 36px / 36px | 36px / 36px |
| Heading 5 | PP Cirka | -0.04em | 30px / 100% | 28px / 100% | 26px / 100% | 24px / 100% |
| Body Copy L | ABC Ginto | 0 | 20px / 130% | 18px / 130% | 18px / 130% | 16px / 130% |
| Body Copy M | ABC Ginto | 0 | 16px / 140% | 16px / 140% | 14px / 140% | 14px / 140% |
| Body Copy S | ABC Ginto | 0 | 14px / 18px | 13px / 18px | 13px / 18px | 13px / 110% |

**Print scale** (PDF at 96dpi CSS px):

- Cover title: Cirka 58-66px, line-height 1.0
- Section title: Cirka 36px, line-height 1.08
- Lead: Ginto Medium 14.5px, line-height 1.5
- Body: Ginto 12.5-13px, line-height 1.6, Muted #555555 or Ink
- Caption: Ginto 10-10.5px, Soft #8A8A8A (report) or Muted
- Big figure: Cirka 54-76px, Blue #4348DC, line-height 0.9

**Fonts and licensing.** PP Cirka and ABC Ginto are licensed, purchased fonts. Lorikeet employees install them from the shared Drive folder. The font files are never embedded in, attached to or redistributed with anything shared outside Lorikeet (no public repos, zips, web uploads or emailed files). Rendered PDFs carry font subsets, as every PDF does; that is allowed. Everyone else renders with the fallback stacks (the skill's --fallback-fonts flag, even on a machine that happens to have the fonts), or buys a licence from the foundry.


- Lorikeet employees: install the fonts from the Google Drive folder https://drive.google.com/drive/folders/1M47LZq8kPJuzj9urM0JFdCh_obkF45gx (`Shared drives/Marketing/01 Brand/Typeface/ (PPCirka Regular.zip, Dinamo Order 2025.zip)`; shared with the all@lorikeetcx.ai group: every Lorikeet employee opens it with their lorikeetcx.ai Google account; outsiders cannot). Unzip both files and install every .otf.
- Never redistribute or embed the font files publicly.
- Everyone else: the fallback stacks above (Georgia for Cirka, Helvetica or Arial for Ginto), or a licence from the foundries: [PP Cirka](https://pangrampangram.com/products/cirka), [ABC Ginto](https://abcdinamo.com/typefaces/ginto).

## 7. Layout and grids

Spacing base 4px; scale 4, 8, 12, 16, 24, 32, 40, 48, 64, 80, 120px; section gaps 40 and 80px.

| Radius | px | Use |
|---|---|---|
| `--lk-radius-input` | 8 | Inputs; the outlined pricing card. |
| `--lk-radius-card` | 16 | Web cards and panels (no border). |
| `--lk-radius-window` | 24 | Product UI windows and product stills placed on a page. |
| `--lk-radius-social` | 32 | White cards on social graphics. |
| `--lk-radius-pill` | 9999 | Buttons and the floating nav (web and print). Email buttons use 0-4px. |
| `--lk-radius-email` | 4 | Email buttons and image corners (0-4px). |

| Shadow | Value | Use |
|---|---|---|
| `--lk-shadow-card` | `0 16px 30px rgba(151,151,151,.3)` | Floating cards (Figma). |
| `--lk-shadow-soft` | `0 4px 80px rgba(0,0,0,.1)` | Large soft lift (Figma). |
| `--lk-shadow-nav` | `0 6px 73px rgba(151,151,151,.3)` | Floating nav pill. |
| `--lk-shadow-print` | `0 4px 32px rgba(0,0,0,.06)` | White cards in PDFs. |
| `--lk-shadow-button-hover` | `0 4px 20px #727272` | Primary button hover (web only). |

### Grids per format

| Format | Grid |
|---|---|
| Web page | 1200px content column centred, 12 columns, 24px gutters; 40px side margins on tablet, 20px on phone. Sections 80px apart (40px on phone). |
| PDF pages: A4 only (210 x 297mm, 794 x 1123 CSS px at 96dpi) | The report page system: padding 110px top, 56px sides, 80px bottom; #FAFAFA ground with a #D9D9DE dot grid (1.3px dots every 28px, offset 14px); logo 19px tall at top 44 / left 56 (28px tall at top 58 on covers); running head 10px Soft at top 47 / right 56; footer 10px Soft at bottom 40, source line left, lorikeetcx.ai link (with UTMs) and page number right. Optional 3mm bleed with crop marks. US Letter is not used. |
| Slides 16:9 (1600 x 900, HTML) | The social 16:9 system: 64px side inset, logo 38px tall at left 64 / top 56, content frame from top 132 to bottom 64. Spectrum slides: the real spectrum image blurred 18px + 16% grain, all-white logo, white cards radius 32. Content slides: #FAFAFA with a #DCDCDC dot grid (radial-gradient 1.11px, transparent 1.33px, every 26.67px: the /read page's 1px / 24px scaled from 1440 to 1600), colour logo, white cards radius 20 with shadow 0 4px 40px rgba(0,0,0,.07). One idea per slide. |
| Social 1:1 (1080 x 1080), 4:5 (1080 x 1350), 16:9 (1600 x 900) | 64px margins; logo 56px from the top at 38px tall; content block from 132px down; white card radius 32, padding 56 to 64; 18px between cards. |
| Bifold brochure (A4 landscape sheets folded to two A5 portrait panels) | Each panel 40px outer margin plus 20px either side of the fold, same furniture as the A4 pages; outside sheet = back (left) + cover (right), inside sheet = two inner panels. |
| Email | 600px max width, centred, 24px side padding, web-safe fonts. |

Website images are 1:1 squares (the /product/coach page is the only exception). Product stills are 2048 x 2048.

## 8. Components

**Buttons**

- Pill shape (radius 9999). Primary: Ink #1A1A1A fill, White text, Ginto Medium. Sizes: Small 26px tall (12/8 padding, 11/18 type), Medium 34px (16/12, 14/18), Large 42px (24/16, 16/21).
- Secondary: transparent with a 1px stroke and text in the colour's 900 (Blue 900 #1E2060); hover fills 900 with the 50 tint as text.
- Paired CTA: "Get a demo" (primary, first) then "Start free trial" (secondary outline, second).
- On a gradient or dark ground: White fill with Ink text for the primary, white 1px outline for the secondary.
- Email buttons are rectangles with 0-4px radius, Ink or Blue fill, Helvetica/Arial.

**Cards**

- Web cards: 16px radius, no border, flat White or a 50 tint, padding 24-32px.
- Quote cards: a 900 ground (Blue, Green, Pink or Red 900) with White Cirka quote text.
- Cards sit on space, not on dividers: separate them with the gap (16px), not lines.

**Stat block.** One big Cirka figure in Blue #4348DC (or White on a gradient), then one short Ginto line saying what it means, then the source in Muted. One stat per block.

**Quote block.** Cirka at 1.1-1.2 line-height, verbatim (dashes inside a customer quote stay as written), followed by name, role and company in Ginto Muted. No quotation-mark ornaments.

**Charts**

- Bars are Bar grey #C9CAD6 on a Track #EFEFF2; the one answer the piece is about is Blue #4348DC. Exactly one highlighted bar on web and social charts. Report-system bar charts (deck chart pattern, report PDFs) may highlight the top answers the finding is about with the spectrum fill (a real grouping from the source, such as "a week or longer"); everything else stays Bar grey.
- Values written at the end of the bar in Cirka or Ginto Medium; no gridlines, no dashed lines, no axis boxes.
- Rounded bar ends (radius half the bar height).
- Always a base line under the chart: "Base: all respondents (n=1,000)." and the source.
- Never 3D, pie charts with more than 3 slices, multi-shade segmented bars or sparklines in chips.

**Report system components** (reports, slides, brochures, one-pagers):

- Report card: white, radius 20, padding 32 (web and slides) with shadow 0 4px 40px rgba(0,0,0,.07); in PDFs radius 20, padding 22 x 24, no shadow.
- Panel: #F2F2F3 (PDF) or #F2F2F2 (web, slides), radius 22, padding 24 x 26.
- Cover pill (the only pill): white with Blue #4348DC Ginto 500 text, sentence case, the date or document type ("November 2026 Report", "Company overview"). Only on the hero or cover, at the top right, level with the logo: slides 19px text, 38px tall at top 56 / right 64, no ring on the spectrum; A4 pages 11px text, 30px tall at top 56 / right 56 with a 1px Blue 100 #CDCEF3 ring on the dotted page. Class cover-pill in the templates. There is no eyebrow pill: section titles, slides, pages, cards, social graphics and email start with the title itself.
- Finding card (on the spectrum): white at 90%, radius 18 to 22, serif Blue number, Ginto text, a pink stroke glyph 56 to 64px at the top right (a ring for a share, two bars for a comparison).
- Key-finding row (PDF): grid 28px / 1fr / 64px, pink 10.5px number, serif Blue figure 54px, 16.5px headline, 13px muted text, 64px glyph, #E1E1E4 row rules.
- Hero duo: spectrum block holding two white cards, giant Blue Cirka numbers and Ink captions (in slides; white captions on the spectrum measured 2.0 to 3.1:1). Report PDFs keep their published white-on-spectrum duo. Callout: spectrum, serif number left, short white text right.
- Finding highlight (PDF): #F6F6FD, radius 16, padding 14 x 18, key phrase bold Blue. Interpretation: white, 3px pink left rule, radius 0 14 14 0.
- Bars: web and slides value (serif Blue) | track #F0F0F4 radius 999 | label; PDF label | track #ECECEF radius 5 | value. Top answers take a spectrum slice, the rest Blue 100 #CDCEF3, muted answers #C9C9D3.
- Pull quote: a spectrum block with white serif text and a 14px Ginto cite. Verbatim grid: 3 columns of white cards with a 1px #EFEFF3 edge, serif text, curly quotes, no attribution.
- Implications: serif pink number, serif heading, muted text. Methodology: a two-column white card (web, slides) or a list with 6px Blue dots (PDF).
- Closing CTA: cta-spectrum block, radius 24 to 28, white serif heading, paired pills: filled white with Ink text first (Get a demo), ghost (white 16% fill, 1px white 60% ring) second (Start free trial).
- Chat bubbles (covers only): agent rgba(255,255,255,.18) with a 1px white 50% ring, radius 16 16 16 4; customer white with Ink text, radius 16 16 4 16.
- Cover quote cards and chat bubbles carry only the quote: no label, no uppercase speaker or section line (no "In their own words").

**Tables**

- Header in Ginto Medium 10.5-12px Muted; rows separated by 1px Rule #E3E3E6 hairlines (tables are the one place hairlines are allowed); numbers right-aligned with tabular figures; no zebra stripes; no outer border.

## 9. Imagery

- Product UI only from the published PNG and MP4 assets. Never draw, generate or mock up Lorikeet product screens.
- Product stills sit on their own gradient ground inside the asset; place them whole at radius 24, never cropped into the UI.
- People: real photos only, from Lorikeet customer stories or Lorikeet's own team photography, with permission. No stock photography. No AI-generated people unless clearly labelled as illustrative.
- Customer logos only for customers listed on lorikeetcx.ai/customer-stories.
- Icons: Lucide (stroke) in Ink or Blue, 1.5-2px stroke. No emoji in brand material.
- Images are square (1:1) on the website.

## 10. Product UI assets

These are the only product visuals for brand material. Each is real Lorikeet UI rendered over its own ground. Each product and industry tile is a Rive animation (webgl2 runtime) over its own gradient ground. The PNG is the 2048 x 2048 end frame; the MP4 is one 1080 x 1080 loop. Teams using Rive can load the .riv with the artboard and state machine listed.

| Tile | Still | Loop | Rive | Live page |
|---|---|---|---|---|
| Guardrails | [PNG 2048](https://framerusercontent.com/assets/4uGMG3FtaSl2iHR2fH2Pwxrdvc.png) | [MP4 1080](https://framerusercontent.com/assets/QCJHVGl2kSizf6u0L8ntnKeMkEY.mp4) | [.riv](https://framerusercontent.com/assets/JDyldg5WyAXzsJBfaxHfQFieBuQ.riv), artboard "01 Control", state machine "Control" | [page](https://www.lorikeetcx.ai/product/guardrails) |
| Trust | [PNG 2048](https://framerusercontent.com/assets/2brAsMIqx4SAzMkIbvOW36K33s.png) | [MP4 1080](https://framerusercontent.com/assets/vKQevNLZO62VW5J7QpkLAzJzgaY.mp4) | [.riv](https://framerusercontent.com/assets/PhhUaesYJMWb1WEhMeoD93wZTA.riv), artboard "02 Trust", state machine "Trust" | [page](https://www.lorikeetcx.ai/product/trust) |
| Quality assurance | [PNG 2048](https://framerusercontent.com/assets/F6fu1n3huePhFlidyKvKnmO76E.png) | [MP4 1080](https://framerusercontent.com/assets/3ODcqAbozIPxyfwJi0Qfcjlkg.mp4) | [.riv](https://framerusercontent.com/assets/13QVTElfKFMOg1ayGLdJIVkGpM.riv), artboard "PRD QA Quality square", state machine "PQA Play" | [page](https://www.lorikeetcx.ai/product/quality-assurance) |
| Simulations | [PNG 2048](https://framerusercontent.com/assets/YmmZbraI2nYbGmVh9Idlq5xys.png) | [MP4 1080](https://framerusercontent.com/assets/ay0PDWdUeQfcD7VjsapcKAe8h4.mp4) | [.riv](https://framerusercontent.com/assets/ktGp1dEi3mZN0vIOzS8nrAuDE.riv), artboard "03 Testing", state machine "Testing" | [page](https://www.lorikeetcx.ai/product/simulations) |
| AI agents | [PNG 2048](https://framerusercontent.com/assets/b2mtiwM7dmcbaX9UmZ6jUxm58M.png) | [MP4 1080](https://framerusercontent.com/assets/w8y9PfNFBMa8XLSPeCbaHBFmbA4.mp4) | [.riv](https://framerusercontent.com/assets/WJnP2zerUw0R9yLeopXsi6LdrA.riv), artboard "PRD Agents square", state machine "Agents" | [page](https://www.lorikeetcx.ai/product/ai-agents) |
| How it works | [PNG 2048](https://framerusercontent.com/assets/rVC2SSro2etdvoXZXgqMxzplYg.png) | [MP4 1080](https://framerusercontent.com/assets/AFlKX60A69JvyKh4hThKNeUQLk.mp4) | [.riv](https://framerusercontent.com/assets/KtVvJEXzBMpXjULVgYjNEjEPlT0.riv), artboard "PRD How square", state machine "How" | [page](https://www.lorikeetcx.ai/product/how-it-works) |
| Outbound | [PNG 2048](https://framerusercontent.com/assets/F7RAK1zc6dxFrtu86ao87IjL0.png) | [MP4 1080](https://framerusercontent.com/assets/iTojg0ohdqEUnlWc1NX4r1D8dA.mp4) | [.riv](https://framerusercontent.com/assets/ZgbxSLNb5mEeOQ1YzwXpHucEuA.riv), artboard "PRD Outbound square", state machine "Outbound" | [page](https://www.lorikeetcx.ai/product/outbound) |
| Credit unions | [PNG 2048](https://framerusercontent.com/assets/lLPcEWtLwVY4u3XVn1ItPO8repk.png) | [MP4 1080](https://framerusercontent.com/assets/JVYRQkuFQvJZyKgGrOT2qG1LYHI.mp4) | [.riv](https://framerusercontent.com/assets/laehCAEt1hMzsxhra1yZLWAq8Q.riv), artboard "CU0 Hero square v2", state machine "CU0 Play v2" | [page](https://www.lorikeetcx.ai/industry/credit-unions) |
| Financial services | [PNG 2048](https://framerusercontent.com/assets/eU9tOBdbfIDA1LTrIxC4OSEPGo.png) | [MP4 1080](https://framerusercontent.com/assets/qWSXAetaLalEXTjbym3pi9KLc.mp4) | [.riv](https://framerusercontent.com/assets/suAjymF5M5LayBI5hqrCyoyAIg.riv), artboard "IND J3 Payment square v2", state machine "IJ3 Play v2" |  |
| Healthcare | [PNG 2048](https://framerusercontent.com/assets/GrFwRL2hrYXCpvhgbtO0SPwrAYY.png) | [MP4 1080](https://framerusercontent.com/assets/krTVNPTABsk1QdGfxnpVOAWMZw.mp4) | [.riv](https://framerusercontent.com/assets/ujGGxVMibq0fw5iqvdgkAcXVFM.riv), artboard "IND K2 Branch square v2", state machine "IK2 Play v2" |  |
| Insurance | [PNG 2048](https://framerusercontent.com/assets/pSGVca5ZGzCHM0tnCZ9YEVRNdY.png) | [MP4 1080](https://framerusercontent.com/assets/K0slBtdvC6Gp7orByKrmSEgIRo.mp4) | [.riv](https://framerusercontent.com/assets/nVJLqMOBeTNayl2nuHZpj91Q.riv), artboard "IND L2 Claim call square v2", state machine "IL2 Play v2" |  |

**Social layouts** (the approved report card system; templates in the skill):

| Layout | Use | Files |
|---|---|---|
| Stat | One lead figure for the LinkedIn feed. 1:1 or 4:5. | [PNG 2160x2160](https://framerusercontent.com/assets/yCMKk2cKUBoyEUiaiswDayKqBA.png), [JPG 1200x1200](https://framerusercontent.com/assets/Zt5iR8U05nfGFK9651py4QG4fI.jpg) |
| Quote | A verbatim line from a respondent. 1:1. | [PNG 2160x2160](https://framerusercontent.com/assets/bj4O9rsnMXPuKNK9UhaEXdFBh8.png), [JPG 1200x1200](https://framerusercontent.com/assets/OvXVWduKhtkpqXgkt0UwDPcRHoE.jpg) |
| Chart | Ranked answers as bars, with the top answer in blue. 4:5. | [PNG 2160x2700](https://framerusercontent.com/assets/crNSTrO4vdjhw63Uxb2yCy4NP8c.png), [JPG 960x1200](https://framerusercontent.com/assets/TdlBGPHVpCi6Ohmj2TKYSzpUE.jpg) |
| Compare | Two figures side by side, landscape for X and LinkedIn. 16:9. | [PNG 3200x1800](https://framerusercontent.com/assets/PUGGXxNURZAhrxzU2K36SOVz6k.png), [JPG 1200x675](https://framerusercontent.com/assets/8jSGdqRkbgQJctkJ5JG7bBIGvVA.jpg) |
| Bento | Four findings on one card, for a carousel cover or summary. 4:5. | [PNG 2160x2700](https://framerusercontent.com/assets/zBVbrx3S8Fzj4fdlTIBEfuss5g.png), [JPG 960x1200](https://framerusercontent.com/assets/Iu54AtPjynIyol2JeOs8FPkx4c.jpg) |

## 11. Slop list (what Lorikeet's design never does)

- Tags, pills or chips used as labels or eyebrows above headings ("01 / FEATURES", "NEW", "Finding 01", "Introduction", category chips). The one pill is the cover pill, top right of the hero or cover.
- Section numbering as decoration (01, 02, 03 eyebrows; big numerals beside steps).
- Divider lines between sections, hairline rows in lists, column dividers, frame grid lines.
- Containers with borders, bordered cards plus drop shadows plus grey fills on the same element.
- More than one grey for text; opacity soup (many alpha shades of one colour).
- Italic accent words, Instrument Serif or any non-brand display font, tight negative tracking on new Ginto text.
- Fake or over-detailed product UI, code breadcrumbs (snake_case tool names, JSON blocks) and invented dashboards.
- Detailed diagrams, timelines with dots and connector lines, arrows between cards.
- Status pills, delta chips, sparklines in metric chips, striped table rows, dashed gridlines, 3-shade segmented bars.
- Initials-in-circle avatars instead of real photos; stock photos; AI people.
- Hard-edged linear gradients, gradients behind body text, gradient text.
- Emoji, decorative quotation marks, ornamental icons beside every heading.
- Retyping the logo, recolouring it, or putting it on a busy ground.
- Em dashes or en dashes in copy Lorikeet writes.

Exception: The reports PDF system's own components (tracked caps captions, Cirka kerning, white cards on a grey panel, spectrum gradient cards, table hairlines, row rules in idea-in-brief panels, the Soft caption grey next to Muted body text, short white supporting lines on spectrum blocks) are part of an approved system. "The report system" means every piece built on it: report PDFs, HTML slide decks, brochures, one-pagers, press releases and the /read pages. Those pieces use the components as the templates ship them; everything else (web sections, social cards, emails, ads) follows the slop list strictly. Numbered markers (01, 02, 03) stay only for a real sequence: the report's own finding numbers or a list of priorities.

## 12. Output recipes

Each recipe names its template in the lorikeet-brand skill (zip above) and the checks it runs. Without the skill, the same steps apply by hand.

### Slide deck (custom-coded HTML, 16:9 at 1600 x 900)

Template: `templates/slides/deck.html`

1. No code? Start from the hosted starter deck (https://www.lorikeetcx.ai/brand/slides/starter-deck.txt, also templates/slides/starter-deck.html in the skill). It is self-contained (every image embedded, no downloads): copy it, keep the style blocks and the embedded images, fill the FILL slots, open in Chrome and print to a 16:9 PDF. With the skill and Python, use the JSON-driven deck.html below.
2. Start a working copy: python3 templates/lib/render.py init deck work/ (template, report.css and assets in one folder you can hand over).
3. Edit the JSON block inside deck.html: one object per slide. Patterns from the report components: cover (spectrum, date pill top right, giant Cirka headline, serif deck, chat bubble), brief (idea-in-brief panels), findings (key findings grid on the spectrum, blue numbers, pink ring or bar glyphs), section (chapter opener), statement, stat (one Cirka number + one Ginto sentence together in the middle of a white card on the spectrum), duo (two figures on white cards inside a spectrum block, Blue Cirka figures and ink captions), chart (report bars, top answers in a spectrum fill), quote (spectrum pull-quote block), verbatims (3-column verbatim cards), implications, method (methodology), product (real product still in a skill-card layout), closing (spectrum2 CTA with paired pills).
4. One idea per slide. Every figure verbatim from its published source; quotes verbatim in curly quotes.
5. Contrast: small text on the spectrum measures 2.0 to 3.4:1 against the real pixels, below WCAG, so figures and captions on spectrum blocks sit on white cards (stat, duo, findings) and source lines are Ink. render.py deck samples the pixels behind duo text and source lines and prints CONTRAST WARNING below 4.5:1 (under 24px) or 3:1 (24px and up).
6. Fit: a chart slide takes up to 6 rows under a one-line title (two-line labels count double); the brief, verbatims and implications patterns hold three panels or quotes and three to five rows. render.py prints LAYOUT WARNING when anything runs past the frame: shorten, drop rows (say so in the base line) or split the slide.
7. Source lines: a small footer source line (16px, Muted #555555 on the dotted page, Ink #1A1A1A on the spectrum, where white measures below 4.5:1) appears only on slides that present data: stat, duo (hero duo stat), chart (bar chart), findings (key findings grid) and verbatims. None on cover, section, statement, quote, product or closing. Set "source" once at the top of the JSON block; a slide can override it or hide it with "source": false.
8. Preview in a browser (?slide=N shows one slide). PNG per slide: python3 templates/lib/render.py deck deck.html out/. PDF: render.py pdf deck.html deck.pdf --size slide.
9. Run python3 scripts/check.py deck.html out/ (add --source <source text> to verify every %).

### PDF one-pager (A4)

Template: `templates/pdf/one-pager.html`

1. No code? Start from the hosted self-contained starter (https://www.lorikeetcx.ai/brand/docs/starter-one-pager.txt, every image embedded): replace the text, keep the styles and embedded images, print to an A4 PDF from Chrome.
2. Start a working copy: python3 templates/lib/render.py init one-pager work/ (self-contained folder you can hand over).
3. Keep the structure: logo, hero panel on the spectrum image with one Cirka headline, lead, three points, three fact tiles, a quote card, the paired CTA, the legal line. The quote card holds one of the published customer quotes in section 1, or, if none fits, a Blue 900 statement card with one approved fact in Cirka (no quote marks).
4. Render (A4 only): python3 templates/lib/render.py pdf one-pager.html out.pdf [--bleed 3].
5. Run check.py on the PDF and the HTML; the PDF must be exactly one page.

### Brochure (A4 pages on the report system)

Template: `templates/brochure/brochure.html`

1. No code? Start from the hosted self-contained starter (https://www.lorikeetcx.ai/brand/docs/starter-brochure.txt, 7 A4 pages, every image embedded): replace the text, keep the styles and embedded images, print to an A4 PDF from Chrome.
2. Start a working copy: python3 templates/lib/render.py init brochure work/. A product or sales brochure (no research figures) uses cover, intro with side panel, the product and security page (page 6b: a real product still beside four trust rows, three fact tiles and a Blue 900 callout, every line from section 1), and the closing back page; the key findings and finding pages are for research brochures. Delete the sample pages you do not use.
3. Page types, each <section class="page">: cover (hero block on the spectrum + 3 stat tiles), intro with side panel, key findings rows (pink numbers, blue Cirka figures, ring or bar glyphs), finding page (spectrum figure block, chart card, finding highlight, interpretation), implications, customer story card, product and security (product still beside trust fact rows, three fact tiles, Blue 900 callout; approved facts only), closing back page (spectrum2 block, paired CTA, contact).
4. Each page: serif title, lead, card (no eyebrow pill: the cover pill, top right, is the only pill). Furniture (logo, running head, footer with page number) is in the template; page numbers are filled in automatically.
5. No box-shadows in print; Cirka gets word-spacing .09em; build on macOS Chrome when the page has tracked uppercase.
6. Render: python3 templates/lib/render.py pdf brochure.html out.pdf [--bleed 3]; check the page count equals the number of sections, then run check.py.

### Bifold brochure (A4 landscape, folds to A5)

Template: `templates/brochure/bifold.html`

1. Sheet 1: back panel (spectrum2 CTA block + contact tiles) and cover panel (spectrum hero with the white logo + 3 stat tiles). Sheet 2: introduction with idea-in-brief rows, and key findings with a spectrum pull quote.
2. Render: python3 templates/lib/render.py pdf bifold.html out.pdf --size a4-landscape [--bleed 3].

### Report-style PDF (multi-page, A4)

Template: `templates/pdf/report.css`

1. Use brochure.html as the starting point and templates/pdf/report.css for every component (cover, findings, charts, dumbbells, stacked bars, implications, methodology, closing).
2. Spectrum only on the cover, hero figure blocks, callouts, pull quotes, top-answer bar fills and the closing block; everything else flat white cards on the dotted page.

### Social cards

Template: `templates/social/render.py`

1. Write a JSON spec (see templates/social/example.json): card type stat, quote, chart, compare or bento; format 1:1, 4:5 or 16:9.
2. No source line, URL, hashtag, date stamp or "New report" label on the image itself (unlike data slides in a deck, social images never carry a source line): put the source in the post text. Exact figures only.
3. Render: python3 templates/social/render.py spec.json out/ (add --fallback-fonts if you are not a Lorikeet employee); run check.py on the folder and on spec.json with --source, which checks every figure that lands on the cards.

### Custom gradient ground

Template: `templates/gradient/make_gradient.py`

1. Report-system pieces use the real spectrum images (hero-spectrum and cta-spectrum), never a CSS gradient. For other grounds, render an image with make_gradient.py (preset or 1 to 4 ground hues) and place the PNG.
2. Use a preset when one fits: blue-pink (blue top left to pink bottom right), warm (orange, pink, rose, red, magenta), spectrum, violet, sunset, mint. Use --hues (1 to 4 of the ground hues, --angle in CSS degrees: 135 runs top left to bottom right) only for a mix no preset covers.
3. Sizes: 1080x1080 (1:1), 1080x1350 (4:5), 1600x900 (16:9 slide and social), 1920x1080 (16:9 banner or video).
4. python3 templates/gradient/make_gradient.py --preset blue-pink --size 1080x1080 --out out/blue-pink-1x1, or --preset warm --size 1920x1080 --out out/warm-16x9. The PNG is the deliverable; the CSS and SVG it also writes are previews only.

### Press release (A4)

Template: `templates/pdf/press-release.html`

1. python3 templates/lib/render.py init press-release work/, then replace the example words and keep the structure: running head, spectrum hero with one white Cirka headline, "For immediate release" and the date (a city only if the team gives one), a Ginto Medium lead, two to four short paragraphs, the side panel (media contact contact@lorikeetcx.ai unless the team names a person, press kit, trust centre), the boilerplate verbatim as "About Lorikeet", footer.
2. No figures, findings or quotes unless they are published; a spokesperson quote needs that person's sign-off. US spelling. Every press release is approved by the Lorikeet team before it goes out.
3. Render: python3 templates/lib/render.py pdf press-release.html out.pdf; page 1 must be one A4 page with no LAYOUT WARNING; run check.py.

### Email header and body

Template: `templates/email/header.html`

1. 600px table layout, Georgia headlines and Helvetica/Arial text (no web fonts), 1px hairlines, rectangular 0-4px buttons, the logo as the hosted email PNG (https://framerusercontent.com/assets/iO9HQvXV6aILjOGxo0dFvMkXRUY.png at width 116, about 24px tall, as the template ships it; never smaller), UTMs on every link. No gradient images in email.
2. An email header is the masthead row (logo left, issue or date right), a 1px Rule hairline, then the title in Georgia and one Muted line. Screenshot it with: python3 templates/lib/render.py png header.html header.png --w 648 --h 520 --scale 2 (crop to the header).
3. One lead story, then compact rows, one tinted block at the end. Run check.py.

### Web page section mock-up (custom-coded HTML)

Template: `templates/pdf/report.css`

1. 1200px column, the live type scale, 16px card radius, square images; product visuals only from the product stills; paired CTA Get a demo then Start free trial.

## 13. QA checklist

A piece is ready to hand over when every line holds:

- [ ] Every outbound link has UTM parameters.
- [ ] Every % appears verbatim in its source (check.py --source <file>).
- [ ] PDFs are A4; slides are 1600 x 900 HTML.
- [ ] Every colour is a palette hex with a job here; scoped colours (print pink, product UI blue) only in their scope.
- [ ] The logo is the real file (SVG or PNG), the right variant for the ground, at least 24px tall on screen, or in print at least 15mm wide (lockup) or 5mm wide (icon alone), with clear space.
- [ ] No retyped wordmark.
- [ ] Type: Cirka for display and numbers, Ginto for text (or the fallback stacks); Inter only inside product UI.
- [ ] No em or en dashes in Lorikeet-written copy.
- [ ] Every claim and figure is in the approved facts or a published Lorikeet page, with its source; no internal data.
- [ ] Paired CTA reads Get a demo then Start free trial.
- [ ] Text contrast at least 4.5:1 (3:1 for 24px and larger).
- [ ] Body text never sits directly on a gradient.
- [ ] Product UI comes only from the published assets.
- [ ] Nothing from the slop list.
- [ ] No font files included in anything shared.
- [ ] scripts/check.py passes.

## Changelog

- 2026-11-28: Starters are self-contained: the starter deck, one-pager and brochure embed every image (WebP data, inline SVG logos), so they work in sandboxes that block image downloads. New hosted one-pager and brochure starters. Brand assets folder in Drive for Lorikeet employees.
- 2026-11-27: Pill rule: the white date or document-type pill appears only on the hero or cover, top right. Every eyebrow pill removed from slides, brochure, bifold and report.css; check.py fails any other pill.
- 2026-11-27: For AI assistants brief at the top, hosted starter deck and pattern renders, slide type scale, Never list, Blue 900 limited to the one-pager and brochure (after an off-brand ChatGPT deck).
- 2026-11-26: v0.1.0 first build from the press kit, Figma tokens, reports system, Rive docs, tone skill and design rules.
