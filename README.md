# Carousel skill

<p align="center">
  <img src="examples/dinner-plan-six-slides/png/01-the-group-chat.png" width="270" alt="First slide of a six-slide swipe post: the group chat can't pick a date">
  <img src="examples/six-slides-swipe-post/png/01-the-bag.png" width="270" alt="First slide for a coffee roaster: you spent RM 60 on coffee that tastes like cardboard">
  <img src="examples/fourtype-16-profiles/png/01-hook.png" width="270" alt="First slide of a reference-card set: four patterns, sixteen blends">
</p>

1080x1350 slides for Instagram, X, LinkedIn or WhatsApp, one idea per slide, and a first slide nobody scrolls past. You describe the brand and the point. The skill writes the copy from the brand's own material, builds one HTML file that renders every slide, and measures the rendered pixels in a real browser before anyone sees it. It shows you the storyboard, and the PNGs come after you approve.

It has two modes: a swipe post of six slides, which is the default, and a set of reference cards that share one grid.

Running it costs nothing: no API key, no image service, no design software. The pictures are drawn as SVG inside the file.

## Gallery

Every slide below is a PNG in this repo, in posting order. Click one for full size.

### [Dinner plan, six slides](examples/dinner-plan-six-slides/index.html)

The default mode: one situation every group chat has been in, one big line per slide, and a last card worth saving. The caption and alt text for each slide are in `post-copy.json`.

<p align="center">
  <img src="examples/dinner-plan-six-slides/png/01-the-group-chat.png" width="270" alt="Slide 1, the group chat">
  <img src="examples/dinner-plan-six-slides/png/02-bard.png" width="270" alt="Slide 2, bard">
  <img src="examples/dinner-plan-six-slides/png/03-commander.png" width="270" alt="Slide 3, commander">
  <img src="examples/dinner-plan-six-slides/png/04-strategist.png" width="270" alt="Slide 4, strategist">
  <img src="examples/dinner-plan-six-slides/png/05-guardian.png" width="270" alt="Slide 5, guardian">
  <img src="examples/dinner-plan-six-slides/png/06-the-card.png" width="270" alt="Slide 6, the card">
</p>

### [Coffee roaster, six slides](examples/six-slides-swipe-post/index.html)

The same mode for a brand other than FourType. Every picture is drawn in SVG, with no photographs and no generated art. Northline is a made-up roastery, and `northline.example` is the reserved documentation domain, so nobody mistakes it for a real shop.

<p align="center">
  <img src="examples/six-slides-swipe-post/png/01-the-bag.png" width="270" alt="Slide 1, the bag">
  <img src="examples/six-slides-swipe-post/png/02-not-the-grinder.png" width="270" alt="Slide 2, not the grinder">
  <img src="examples/six-slides-swipe-post/png/03-two-dates.png" width="270" alt="Slide 3, two dates">
  <img src="examples/six-slides-swipe-post/png/04-the-window.png" width="270" alt="Slide 4, the window">
  <img src="examples/six-slides-swipe-post/png/05-ask.png" width="270" alt="Slide 5, ask">
  <img src="examples/six-slides-swipe-post/png/06-the-card.png" width="270" alt="Slide 6, the card">
</p>

### [Sixteen profiles, seventeen slides](examples/fourtype-16-profiles/index.html)

The reference-card option: seventeen cards on one grid and one type scale, in four colour families, with the character art carrying the composition.

<p align="center">
  <img src="examples/fourtype-16-profiles/png/01-hook.png" width="270" alt="Slide 1, hook">
  <img src="examples/fourtype-16-profiles/png/02-pure-sanguine.png" width="270" alt="Slide 2, pure sanguine">
  <img src="examples/fourtype-16-profiles/png/03-pure-choleric.png" width="270" alt="Slide 3, pure choleric">
  <img src="examples/fourtype-16-profiles/png/04-pure-melancholic.png" width="270" alt="Slide 4, pure melancholic">
  <img src="examples/fourtype-16-profiles/png/05-pure-phlegmatic.png" width="270" alt="Slide 5, pure phlegmatic">
  <img src="examples/fourtype-16-profiles/png/06-sanguine-choleric.png" width="270" alt="Slide 6, sanguine choleric">
  <img src="examples/fourtype-16-profiles/png/07-choleric-sanguine.png" width="270" alt="Slide 7, choleric sanguine">
  <img src="examples/fourtype-16-profiles/png/08-sanguine-melancholic.png" width="270" alt="Slide 8, sanguine melancholic">
  <img src="examples/fourtype-16-profiles/png/09-melancholic-sanguine.png" width="270" alt="Slide 9, melancholic sanguine">
  <img src="examples/fourtype-16-profiles/png/10-sanguine-phlegmatic.png" width="270" alt="Slide 10, sanguine phlegmatic">
  <img src="examples/fourtype-16-profiles/png/11-phlegmatic-sanguine.png" width="270" alt="Slide 11, phlegmatic sanguine">
  <img src="examples/fourtype-16-profiles/png/12-choleric-melancholic.png" width="270" alt="Slide 12, choleric melancholic">
  <img src="examples/fourtype-16-profiles/png/13-melancholic-choleric.png" width="270" alt="Slide 13, melancholic choleric">
  <img src="examples/fourtype-16-profiles/png/14-choleric-phlegmatic.png" width="270" alt="Slide 14, choleric phlegmatic">
  <img src="examples/fourtype-16-profiles/png/15-phlegmatic-choleric.png" width="270" alt="Slide 15, phlegmatic choleric">
  <img src="examples/fourtype-16-profiles/png/16-melancholic-phlegmatic.png" width="270" alt="Slide 16, melancholic phlegmatic">
  <img src="examples/fourtype-16-profiles/png/17-phlegmatic-melancholic.png" width="270" alt="Slide 17, phlegmatic melancholic">
</p>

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

The original prompt is **Flyer Carousel** by **Koladele Olaitan** ([publikphigor.com/gift](https://publikphigor.com/gift)). It is free to use, share and change, and this repo starts from it.

Ian's original three slides are the deck that started this repo. They were not made with this skill.

What we changed:

- **It is a skill.** An agent-facing `SKILL.md`, reference files, a template, a validator and a headless exporter. The two things a prompt cannot do reliably are measuring contrast on the rendered pixels and exporting without a click, so those are scripts.
- **Two modes, and the short one is the default.** The original assumed one long deck of cards. Most posts are one argument in six slides, so that is what the skill leads with; the card grid is kept for sets that need it.
- **One big line per slide, in the default mode.** The original's three-part body (power, watch for, try this) is now one line showing the first move, set at display size. The card grid keeps the three beats, but at five words each.
- **The design system is concrete.** Exact hexes, exact type sizes, exact margins, and one line of reasoning each, so someone with no design vocabulary still gets a good result.
- **Hierarchy.** The original deck's labels sat at the same size as the words under them, so every slide read as a form. This system uses a big ordinal, a display headline, one dominant statement, and labels that are genuinely small and tracked.
- **A colour system instead of one palette per slide.** Four hue families with four tints each, so a set of sixteen reads as four worlds with four members, not sixteen unrelated colours.
- **The characters carry the composition.** Hero scale, cut by the slide edge, with the type on a strict grid beside them.
- **Drawn SVG by default.** No image API, no referral link. Image generation is described as one option among three, with no provider promoted.
- **A validator.** `scripts/check.py`, which the original prompt asked an AI to do by eye.
- **The dinner-plan example is Dottie's.** Its storyboard, copy and vector art are hers, redrawn onto this repo's grid so the validator and exporter cover it too.

The ToAPIs referral link in the original is not reproduced here.

## Licence

Code and text: MIT. Fonts: SIL Open Font Licence 1.1 (`assets/fonts/OFL-*.txt`). The four character illustrations in `assets/characters/fourtype/` are FourType's own artwork, included so the example deck renders; they are not covered by the MIT licence.
