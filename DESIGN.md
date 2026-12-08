# Windfall — Design & Content Plan

## Where it comes from

Measured from the reference sites on 2026-12-07 (computed styles in the browser).

| | Wispr Flow /business | Limenzy /website-services |
|---|---|---|
| Background | cream `#FFFFEB`, dark bands `#1A1A1A` | slate `#1C262E` |
| Headings | EB Garamond 400, 75px, tracking −3.75px, italic accent word | Host Grotesk 72px + Playfair Display italic accent |
| Body | Figtree 500, 20px / 26px | Instrument Sans 20px / 28px |
| CTA | lavender `#F0D7FF`, ink text, 8px radius, 16×24 padding | red `#D71921`, pill 180px radius |
| Cards | radius 24–48px, almost no shadows | radius 14–18px |
| Nav | floating rounded bar, pill links, CTA on the right | logo only, floating WhatsApp button |

**What we take:** Wispr's calm look (cream paper, serif headlines with one italic word, lavender CTA, big rounded dark panels, uppercase eyebrows, no heavy shadows).
Limenzy's page structure (it sells, it doesn't just look nice): hero → stats → pain points → services → tool marquee → industries → process → FAQ → audit offer → contact, plus a floating WhatsApp button.

## Tokens

```
--paper:      #FFFFEB   page background
--paper-2:    #F5F4E6   card fill on paper
--line:       #E4E4D0   hairlines, borders
--ink:        #1A1A1A   text, dark panels
--ink-70:     rgba(26,26,26,.7)  body copy
--ink-50:     rgba(26,26,26,.5)  meta
--lavender:   #F0D7FF   primary CTA, highlights
--lavender-2: #E3C2FA   CTA hover
--sage:       #CFE8D5   secondary accent (success / "live")
--on-dark:    #FFFFEB   text on ink panels

serif: "EB Garamond"  — h1 clamp(48px, 7vw, 88px)/1.0, tracking -0.045em; h2 clamp(40px,5vw,64px)
sans:  "Figtree"      — body 18–20px/1.5 weight 500; UI 16px weight 600
radius: 8 (buttons), 24 (cards), 48 (panels), 999 (pills)
section padding: 120px desktop / 72px mobile; container 1200px
```

## Content approach

From researching agency sites: lead with the outcome the owner wants (customers, leads, sales), not a list of tech; be specific; show the pain points; make the first step free and low-risk (audit / call); always offer WhatsApp.

Hero: **"Websites that work while you *sleep*."** — one team for the store, the SEO, and the automations that turn visitors into customers.

Contact: WhatsApp +91 96674 45102, windfalldigital00@gmail.com (set in index.html → WHATSAPP_NUMBER and the Email link).
