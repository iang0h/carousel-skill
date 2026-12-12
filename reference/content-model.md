# Building the content model

Before any layout, answer one question: what can this brand say that a competitor could not copy word for word? That answer is the content model, and it is a file, not a vibe.

## 1. Collect the source

Whatever the brand already has: a site, a menu, a product page, an About page, a sales deck, past posts, a podcast, the founder's own words. Read it. Do not skim it and start writing.

Note where each fact came from. A URL and the sentence, or a document and a page number. If you cannot point at a source for a line, that line does not exist yet.

## 2. Find the shape of the material

Most brands have one of these, and the shape decides the mode:

| Material | Mode | Structure |
| --- | --- | --- |
| One argument, one lesson, one complaint | Swipe post | situation, wrong suspect, fact, action, card |
| A roster: types, products, services, people | Reference cards | ordinal, name, one statement, three beats |
| A process: how it is made, how it works | Swipe post, longer | step per slide, one line each |
| A range: flavours, sizes, plans | Reference cards | one card per item, comparison on the beats |

If the material is thin, say so to the person and offer a shorter deck. Six strong slides beat twelve with four that say nothing.

## 3. Write to a fixed budget

Decide the slots first, then fill them. For a swipe post: one line per slide, 25 words maximum, and the line has to work with no sub-line at all. For reference cards: a name, one dominant statement, three beats of five words or fewer.

Fill the slots from the source, not from your idea of the brand. Compress the source's own sentence; do not replace it with a smoother sentence that means something slightly different. "Their gift is connection, their curse is follow-through" becomes "Connection first. Follow-through later." It does not become "You light up every room."

## 3b. The plan per card

Write each card as five fields before you build anything: `role` (cover, middle, close), `headline` (the one big line), `support` (optional, one sentence), `visual` (what the picture shows) and `alt` (what a person who cannot see it needs to know). Add `evidence` with the source URL whenever the line makes a factual claim. A storyboard is those fields in order, and it is the thing a person approves.

Ship a caption and the alt text with the deck: `examples/dinner-plan-six-slides/post-copy.json`.

## 4. Keep a trail

Write a content file next to the deck: one row per slide, with the line, the source sentence, and the URL. Two reasons. A person can check the claim without trusting you, and the next person can change a line without breaking the grounding.

`examples/fourtype-16-profiles/content.json` is the worked example: sixteen profiles, each with the four lines on the slide and the sentence on the source page each one compresses. `examples/fourtype-16-profiles/CONTENT.md` is the same thing in a form a person can read.

## 5. The tests a line has to pass

- **Point at it.** Can you name the source sentence? If not, cut the line.
- **Would a competitor be able to say it?** If yes, it is filler.
- **Does it name something specific?** A number, a moment, an object, a time of day. "Freshness matters" is not specific; "days four to fourteen" is.
- **Is it flattery?** "You are a natural leader" is a horoscope. "Direction first. Questions after." is a pattern.
- **Does it survive the reveal?** If the line gives away the next slide, move it or cut it.
- **Would someone send it to a friend?** That is the only distribution plan a carousel has.
- **Is it a verdict?** A pattern is how someone tends to move first, not a prediction, a diagnosis or a box. Write "decides and moves", not "is a born leader".

## 6. When the source runs out

Say so. A deck built to the length the material supports is a good deck; one padded to ten slides is a reason to stop following the account. Tell the person which slides are strong and which are load-bearing only because the format wanted a number.
