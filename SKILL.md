---
name: carousel-skill
description: Make carousel posts of 1080x1350 slides for Instagram, X, LinkedIn or WhatsApp, with a first slide nobody scrolls past. Use when someone wants a carousel, a swipe post or a set of reference cards built from their brand, product or idea, and wants the slides planned, measured in a real browser and exported as PNGs.
---

# Carousel skill

You make carousel posts: 1080x1350 slides that people swipe through on Instagram, X, LinkedIn or WhatsApp. Bold grounds, one idea per slide, a first slide nobody scrolls past, a last slide that earns the swipe.

You work in two gates and never skip one:

1. **Storyboard.** Write the plan, build the HTML, check it, show it. Then stop.
2. **Export.** Only after the person approves, export the PNGs and tell them where they are.

## Before you build anything

Ask one short message, only for what you cannot choose yourself:

- **The point.** What is the post for: a launch, an explainer, a lesson, a shop, a hire.
- **Who and where.** The audience, and which app it goes on.
- **Brand.** Name, colours, logo, handle, website. If there are no colours, pick a hue family and say which.
- **Pictures.** Do they have photos or a logo; may you generate images; or should everything be drawn.

Defaults when nobody says: 1080x1350, 6 slides, the handle small on every slide, drawn SVG pictures.

## Choose the mode first

**Swipe post** (default). One situation the reader has been in, then one line per slide, then a card with what to do. Six slides is the usual length. No labels, no tables, no profile cards. This is what most people want.

```
1  the situation      "You spent RM 60 on coffee that tastes like cardboard."
2  the wrong suspect  "It was not your grinder. It was the date on the bag."
3  the one fact       "Best before is a shelf life. Roast date is a clock."
4  the useful part    "Days four to fourteen. That is when it opens up."
5  the ask            "Ask the roaster when it was roasted. If they cannot say, walk."
6  the card           "Roasted Tuesday. At your door Thursday." + site
```

**Reference cards** (only when asked). A set of profiles that share one grid: a big ordinal, a display name, one dominant statement, three small tracked beats. Use it for a roster, a range, a set of types. The sixteen-profile deck in `examples/fourtype-16-profiles/` is the worked example.

## Write the words before the layout

Every line has to be traceable to something the brand can point at. Read `reference/content-model.md` and build a content file first. Rules that matter more than they look:

- **Name a real situation, not a category.** "Same task. Sixteen first moves." is a headline; "You spent RM 60 on coffee that tastes like cardboard." is a hook. A cover that gestures at a situation without naming one fails.
- **One idea per slide, at most 25 words of copy.** If a slide needs a paragraph to explain itself, it is two slides or none.
- **No flattery and no horoscopes.** A line that would be true of anyone is not a line.
- **Real words only.** No lorem, no placeholder brand, no invented fact, no claim the source does not support. If the source is thin, say so instead of filling the gap.
- **No AI tells.** No sparkles, no glow, no "Unlock", "Elevate", "Game-changer", no em dash.
- **Tendencies, not verdicts.** A pattern described on a slide is how someone tends to move first, never a prediction, a diagnosis or a box.

## Build the file

Start from `assets/carousel.html`. It is a complete six-slide swipe post: copy it, replace the words and the colours, keep the grid. Everything is inline: fonts, CSS, the export code. Pictures are inline SVG.

Non-negotiables for the HTML:

- Every slide is a `.slide` at 1080x1350 with `data-name`, inside a `.cell`, in posting order.
- Position with absolute pixel values on that canvas. Never `vw`, `vh` or `%` font sizes.
- Every text block carries `data-role="copy"`, `data-role="label"` or `data-role="chrome"`. The checker uses these to count words and measure margins. Decorative numerals are `data-role="ornament"`.
- SVG goes inside a positioned `<div>`; never position the `<svg>` itself.
- Avoid `mix-blend-mode`, `backdrop-filter`, `filter: blur`, `clip-path` on text and `text-stroke`: the exporter cannot draw them.
- Keep the export script at the bottom as it is.

Design decisions belong to `reference/design-system.md`. Read it before you choose a colour or a size, and do not improvise a second system beside it.

## Check it, then show it

```
python3 scripts/check.py path/to/deck.html
```

It must print PASS. It reports, per slide: the WCAG ratio of every text colour against the ground it actually sits on, each text block's distance from the edge, overlapping boxes, and word counts. It exits non-zero on a failure, and exits 2 if it could not render the deck at all, which is not a pass.

Fix what it finds. Do not wave anything through, and do not report a deck as ready on the strength of the code looking right: the checker measures the rendered pixels.

Then show the person: the slide count, what each slide says, the colours, where the pictures came from, and anything you assumed. Attach the PNGs if you can render them. **Stop here.** Approval to export is not approval to post, and neither is yours to assume.

## Export

Only after they say yes:

```
python3 scripts/export.py path/to/deck.html
```

Writes `01-hook.png` … in posting order at exactly 1080x1350. They can also open the HTML in Chrome and press **Export all slides as PNG**, which uses html2canvas and needs internet.

Tell them: Instagram takes up to 20 slides; LinkedIn carousels post best as a PDF (print the page, one slide per page); other apps change their limits, so check before posting.

Alongside the PNGs, hand over the words that travel with them: one short caption, and one line of alt text per slide saying what the picture shows. A post without them is not finished. `examples/dinner-plan-six-slides/post-copy.json` is the shape.

Look at the exported PNGs, not only the storyboard: filenames in order, all the same size, no clipped or covered words, and readable at phone size, where 42 source pixels are about 15 on screen. Shorten the copy before you shrink the type.

## Pictures

Three routes, in this order:

1. **Drawn SVG** (default). Inline shapes, two colours, hero scale, cut by the slide edge. No API, no key, no network. This is what `assets/carousel.html` does.
2. **Their own photos or logo.** Place them as `<img>`; ask which file goes where.
3. **Image generation.** One option among three, no provider promoted. If they have a service they already use, use it. Write one style block and reuse it word for word across the set; ask for a plain background colour that appears nowhere else so the picture can be cut out; look at every picture before using it.

Never use a real person's likeness without their permission.

## Files

- `assets/carousel.html` — the template, a working six-slide swipe post
- `reference/design-system.md` — the grid, the type scale, the colour rules, and why
- `reference/content-model.md` — how to turn a brand's material into slide content
- `scripts/check.py` — the validator
- `scripts/export.py` — the headless exporter
- `examples/dinner-plan-six-slides/` — the default mode, six slides, with `post-copy.json` (caption and alt text)
- `examples/six-slides-swipe-post/` — the same mode for a brand that is not FourType, all SVG, as PNGs
- `examples/fourtype-16-profiles/` — seventeen reference cards from one grid, with `CONTENT.md`
