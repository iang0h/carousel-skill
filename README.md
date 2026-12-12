# Carousel skill

Make carousel posts: bold 1080x1350 slides for Instagram, X, LinkedIn or WhatsApp, with a first slide nobody scrolls past.

You describe your business. The skill plans the slides, builds one HTML file that renders all of them, checks it with a real browser, shows you the storyboard, and only exports PNGs after you say yes. No design software, no image API needed: the pictures are inline SVG by default.

It has two modes.

**Swipe post** is the default: one situation your reader has been in, then one big line per slide, then a card with what to do. Six slides is the usual length. It is what most posts want.

**Reference cards** is the option for a set that shares one grid: a roster, a range, a list of types. Each card gets a big ordinal, a display name, one dominant statement and three short beats. Three worked examples, each doing a different job.

[Dinner plan, six slides](examples/dinner-plan-six-slides/index.html) is the default mode done properly: one situation every group chat has been in, one big line per slide, a card worth saving at the end. It ships with its caption and per-slide alt text in `post-copy.json`.

[Coffee roaster, six slides](examples/six-slides-swipe-post/index.html) is the same mode for a brand that is not FourType, with no photographs and no generated art: every picture is drawn in SVG. Northline is a made-up roastery and `northline.example` is the reserved documentation domain, so nobody mistakes it for a real shop.

[Sixteen profiles](examples/fourtype-16-profiles/index.html) is the reference-card option: seventeen slides, one grid, one type scale, four colour families, and the character art carrying the composition.

![Six slides in the default mode](examples/dinner-plan-six-slides/png/01-the-group-chat.png)

## What's in it

| Path | What it is |
| --- | --- |
| `SKILL.md` | The skill itself: what an agent reads before it makes anything |
| `reference/design-system.md` | The grid, the type scale, the colour rules, with the reason for each |
| `reference/content-model.md` | How to turn a brand's own material into slide content, without inventing claims |
| `assets/carousel.html` | The template: six slides, all CSS, fonts and export code inline |
| `scripts/check.py` | Validator: contrast, margins, overlaps, word counts, per slide |
| `scripts/export.py` | Exporter: every slide as a PNG at exactly 1080x1350, headless |
| `examples/dinner-plan-six-slides/` | The default mode, six slides, PNGs, caption and alt text |
| `examples/six-slides-swipe-post/` | The same mode for another brand, all SVG, and its PNGs |
| `examples/fourtype-16-profiles/` | Seventeen reference cards, their PNGs, `content.json` and `CONTENT.md` |

## Install

**Claude Code**

```
git clone https://github.com/iang0h/carousel-skill ~/.claude/skills/carousel
```

Then ask: "make me a carousel for my bakery, six slides, why our sourdough takes 36 hours".

**Codex and other CLI agents**

Clone it anywhere and point the agent at `SKILL.md`:

```
git clone https://github.com/iang0h/carousel-skill ~/carousel-skill
```

```
Read ~/carousel-skill/SKILL.md and make me a six-slide carousel for my bike repair shop.
```

**Plain chat (ChatGPT, Gemini, Claude, Copilot)**

Paste `SKILL.md` and `reference/design-system.md` into the chat, then describe your carousel. Chat apps cannot run the scripts, so ask for the HTML file, save it, open it in Chrome and press **Export all slides as PNG**. If you want the validator, run it locally:

```
python3 scripts/check.py path/to/deck.html
```

## The scripts

Both need Chrome or Chromium installed and nothing else. No pip install, no node modules.

```
python3 scripts/check.py deck.html          # exit 0 = every rule passed
python3 scripts/export.py deck.html         # writes deck-dir/png/*.png
python3 scripts/export.py deck.html --slides 2-4
```

`check.py` loads the deck in headless Chrome, measures every text box in real pixels, and reports per slide: the WCAG ratio of each text colour against the ground it actually sits on, the distance of each text block from the slide edge, any overlapping boxes (text on text, text on picture), and the word count. It exits non-zero on any failure. If Chrome is missing it exits 2 and says it could not check, rather than passing a deck it never saw.

`export.py` screenshots each slide at scale 1 with the page furniture hidden, so the PNG is the slide and nothing else.

## Rules the repo holds itself to

- **1080x1350.** Instagram 4:5. Everything is positioned in real pixels on that canvas.
- **4.5:1 minimum** for every piece of text against its ground, computed, not eyeballed.
- **60px safe margin** for text and logos, because platforms crop and overlay buttons.
- **25 words of copy per slide**, plus a short index line and footer.
- **No overlaps.** Text never crosses text or a picture.
- **Slide one names a situation**, not a category. A plain title card is a failure.
- **One big line per slide** in a swipe post. If a slide needs a paragraph, it is two slides.
- **Two gates.** Storyboard first, export only after a person approves. Approval to export is not approval to post.
- **A caption and alt text per slide**, because a carousel without them is not finished.

## Credit

The original prompt is **Flyer Carousel** by **Koladele Olaitan** ([@publikphigor](https://x.com/publikphigor)). It is free to use, share and change, and this repo starts from it.

What we changed:

- **It is a skill, not a prompt.** An agent-facing `SKILL.md`, reference files, a template, a validator and a headless exporter. The two things a prompt cannot do reliably are measuring contrast on the rendered pixels and exporting without a click, so those are scripts.
- **Two modes, and the short one is the default.** The original assumed one long deck of cards. Most posts are one argument in six slides, so that is what the skill leads with; the card grid is kept for sets that need it.
- **One big line per slide, in the default mode.** The original's three-part body (power, watch for, try this) is now one line showing the first move, set at display size. The card grid keeps the three beats, but at five words each.
- **The design system is concrete.** Exact hexes, exact type sizes, exact margins, and one line of reasoning each, so someone with no design vocabulary still gets a good result.
- **Hierarchy.** The original deck's labels sat at the same size as the words under them, so every slide read as a form. This system uses a big ordinal, a display headline, one dominant statement, and labels that are genuinely small and tracked.
- **A colour system instead of one palette per slide.** Four hue families with four tints each, so a set of sixteen reads as four worlds with four members, not sixteen unrelated colours.
- **The characters carry the composition.** Hero scale, cut by the slide edge, with the type on a strict grid beside them.
- **Drawn SVG by default.** No image API, no referral link. Image generation is described as one option among three, with no provider promoted.
- **A validator.** `scripts/check.py`, which the original prompt asked an AI to do by eye.
- **A second mode.** One relatable scene, one big line per slide, a useful last card, as a default; the profile grid kept as the reference-card option. The six-slide dinner-plan example's storyboard, copy and vector art are **Dottie's**, redrawn onto this repo's grid so the validator and exporter cover it too.

The ToAPIs referral link in the original is not reproduced here.

## Licence

Code and text: MIT. Fonts: SIL Open Font Licence 1.1 (`assets/fonts/OFL-*.txt`). The four character illustrations in `assets/characters/fourtype/` are FourType's own artwork, included so the example deck renders; they are not covered by the MIT licence.
