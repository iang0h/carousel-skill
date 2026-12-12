# The design system

Concrete defaults, one reason each. Override the values for a brand; do not override the reasons.

## Canvas

| | |
| --- | --- |
| Slide | 1080 x 1350 (Instagram 4:5) |
| Safe margin | 84px for text and logos, never below 60 (72 is the tightest inset that still looks deliberate) |
| Columns | one text column at x=84, width 500-820 depending on mode; pictures own the right |
| Baseline for figures | feet at y=1240, so the footer row sits below them |

The 60px floor is what platforms crop and overlay buttons with; 84 is the working margin that looks deliberate rather than accidental.

## Type

Two faces, both open licence, both shipped in `assets/fonts/`.

| Role | Face | Size | Tracking |
| --- | --- | --- | --- |
| Display headline / one big line | Archivo Black 400 | 100px (76px when the line is long) | -0.028em |
| Reference-card name | Archivo Black 400 | 84px | -0.022em |
| Dominant statement | Inter 600 | 40px | -0.014em |
| Beat entry / body | Inter 500 | 25px | -0.008em |
| Label, kicker, footer | Inter 600-700 | 13-15px, uppercase | +0.18 to +0.24em |
| Big ordinal | Archivo Black 400 | 250px | -0.035em |

Archivo Black for anything that has to be read at a glance; Inter for anything that has to be read carefully. Two faces is the whole system: a third always looks like an accident.

**Hierarchy is the point.** A deck where the labels and the words under them are the same size reads as a form. The ratio that works: headline 100, statement 40, entry 25, label 13. If a slide has nothing at 100 and nothing at 13, it has no hierarchy.

**Balance long lines.** Set `text-wrap: balance` on headlines and statements. Without it, a two-word orphan sits alone on the last line and the slide looks broken.

## Colour

- **One flat colour per slide.** No gradients, no washed-out pastels, no beige.
- **Every text colour is checked, never eyeballed.** 4.5:1 minimum against the ground it sits on, including the label and the footer. `scripts/check.py` measures the rendered pixels; `scripts/palette.py` refuses to build a ground that cannot carry its ink.
- **Pick the ink from the ratio, not the mood.** A ground either takes near-black (`#0B0B0C`) or off-white (`#FFF3E0`), and the ratio decides.
- **Families, not one-offs.** When a set has groups, give each group a hue and each member a tint inside it. Four families of four reads as four worlds; sixteen unrelated colours read as a sample pack. The sixteen-profile deck: Sanguine gold, Choleric red, Melancholic indigo, Phlegmatic green.
- **Quiet text is still legible text.** Labels and footers use the faintest tint of the ink that still clears 4.6:1, computed per ground. "It looks softer" is not a licence to fail the rule.
- **Decorative numerals** (the big ordinal) are the one exception, and they carry no information the index line does not already carry. Mark them `data-role="ornament"` so the checker reports them instead of silently passing them.

## Composition

- **Pictures at hero scale, cut by the edge.** A figure standing inside a box is a sticker; a figure cropped by the slide edge is a composition. Feet on the 1240 baseline, body bleeding past the right edge.
- **Nothing overlaps text.** Not the picture's bounding box either. If the words and the art compete, the art moves.
- **One thing per slide at one glance.** If you cannot say what the slide is about in four words, it is two slides.
- **Cover:** a real situation the reader has been in, in the biggest type on the slide. A cover that names a category is a title card, and a title card is a failure.
- **Last card:** what to do, where to go, and nothing else.
- **The footer repeats:** brand, address, swipe prompt. Same position on every slide, so the eye learns it and stops reading it.
- **Square corners** unless the brand is rounded.
- **Never let hue alone carry meaning.** If colour says which card you are on, a label or a name says it too. Someone reading on a phone in the sun, or with any colour blindness, still has to be able to tell the cards apart.
- **Phone size is the real size.** At a 390px preview, 42 source pixels are about 15 on screen. Essential supporting copy stays above that; hero copy well above it. Shorten the words before shrinking the type.

## Words

- 25 words of copy per slide, maximum. The index line and the footer are chrome, not copy, and the checker counts them separately.
- One sentence per beat. A comma splice is fine; a subordinate clause usually is not.
- No flattery, no horoscope, no claim the source cannot support.
- Sentence case. Not every slide in caps.

## Things that look like design and are not

- A drop shadow on a flat ground.
- A gradient behind text.
- Three typefaces.
- A label that says what the next line already says.
- Centring everything.
- An icon next to every line.

## Check before showing

```
python3 scripts/check.py deck.html
```

Contrast, margins, overlaps, word counts, and the 1080x1350 canvas, measured in a real browser. A deck that has not been through it is not ready, whatever the code says.
