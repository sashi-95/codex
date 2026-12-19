# 33RD — Brand identity guidelines (site and label)
v1 · 2026-12-13 · Applies to the Ghost site, newsletters, membership, objects and private sessions.
Film-specific rules remain in `brand_identity.md`, `visual_identity.md`, `sound_identity.md`.

## 1. What 33RD is
**33RD — An Independent Label by Musashi Ide. New York.**
One person plans, researches, writes, directs and publishes. AI is an instrument. Authorship,
judgment and responsibility stay with Musashi Ide. There is no team and the site never implies one.

Decision rule: *I create what I believe deserves to exist.* When in doubt about a page, a product or
a sentence, ask whether it passes that rule before asking whether it sells.

## 2. Positioning
Three rooms in one house:
| Room | What it shows | Trust it must earn |
|---|---|---|
| The work (Films, Gallery, Journal) | Art, inquiry, the unknown | Aesthetic and intellectual seriousness |
| The Society | Belonging, process, the weekly brief | Reliability over years |
| Private | Practical AI expertise | Competence and discretion |

**Tension to manage.** THE UNKNOWN and SYMBOLISM content sits next to a $3,000 professional service.
A buyer from a company reads both. Every speculative piece must therefore be labeled as speculation,
and the Private page links only to INTELLIGENCE content.

## 3. Visual system
### Colour
| Token | Hex | Use |
|---|---|---|
| Ivory | #F8F7F4 | Page ground |
| White | #FFFFFF | Membership surfaces, cards |
| Carbon | #111111 | Text, dark rooms (Intelligence Brief, footer) |
| Charcoal | #212121 | Secondary text in long reading |
| Stone | #8B8985 | Rules and large type only (3.3:1 on ivory, fails AA for small text) |
| Stone text | #605D59 | Small meta text on ivory (6.3:1) |
| Stone on dark | #A9A6A1 | Small text on carbon (7.9:1) |
| Deep Crimson | #8A1824 | The red thread: focus rings, one rule per section, links underline. Never a button fill |

Colour lives in the work (forest, threads, films). The interface stays achromatic.

### Type
| Role | Face | Notes |
|---|---|---|
| Display | Cormorant Garamond 500, roman and italic | Hero, headings, quotations. Oldstyle numerals in headings; lining numerals in the 33RD wordmark |
| Reading | Source Serif 4 400/600 | Body, 17–19 px, line height 1.65 |
| Labels | Instrument Sans 400/500, uppercase, tracking .14–.32em | Navigation, eyebrows, metadata |
| Japanese | Hiragino Mincho / Yu Mincho / Noto Serif JP, line height 1.95, `word-break: auto-phrase` | System fonts to keep pages light |
All three Latin families are OFL; files and licences in `theme/assets/fonts/`.

### Space and composition
- Museum hanging, not a feed. Sections vary in scale: full-bleed hero, offset statement, cinematic 2.39:1 film,
  asymmetric journal (7/12 lead, 4/12 list), a dark room for the brief, white room for the Society.
- Generous vertical rhythm: section spacing 5–11 rem depending on viewport.
- Never more than one call to action visible at once.

### Imagery
- **What the threads mean (Musashi Ide, 2026-12-13):** the threads are connections between people. As more people
  arrive, the connections multiply without end. Keep that logic in every use: threads link people and works.
  They are never decoration, a network diagram or a "community" icon. The red thread is the one the eye follows.
- The white forest and coloured threads are the primary asset. On narrow screens the crop must keep the
  threads legible; the theme setting **Hero focus** (center/left/right) controls the crop.
- Supply hero images at 2400 px minimum width. Ghost generates 480/960/1600/2400 variants.
- The 33-second Runway film can replace the hero image (theme setting **Hero video URL**). It never autoplays
  for visitors who prefer reduced motion, and it is muted.
- No brains, robots, glowing circuits, stock photography of people at laptops.

### The wordmark
`33RD` set in the display face (hero) or Instrument Sans, tracking .32em (header, footer, cards).
The existing logo file remains the master once received; the type wordmark is the fallback.

## 4. Voice (short form; full rules in `editorial_guidelines.md`)
Calm, exact, first person, unhurried. Examples that set the tone:
> A red thread leaves the frame. The eye keeps following it.
> Some of my work belongs to the public. Some of it remains here.
> Every experiment begins with my own curiosity. Every work carries my name.
> I run 33RD alone.

## 5. What never appears
Invented customers, testimonials, awards, press, member counts, sold-out labels, countdowns, discounts,
revenue or asset goals, "we", emoji.
