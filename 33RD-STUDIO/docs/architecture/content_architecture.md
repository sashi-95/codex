# Content architecture
v1 · 2026-12-13

## Content types
| Type | Ghost object | Template | Required fields | Cadence (proposal) |
|---|---|---|---|---|
| Essay | post | post | title, excerpt, primary section tag, feature image + alt | 2 per month |
| Intelligence Brief | post, paid | post | `intelligence-brief` tag, excerpt | weekly **only after 8 issues are banked** |
| Studio Diary | post, paid | post | `Studio Diary` tag; founder-provided material only | 2 per month |
| Experiment | post (public or paid) | post | method, data, code link, limits | 1 per month |
| Film | post | Film | `#film`, `#epNNN`, cover image, excerpt (logline), player embed at top of body, director's note, behind the creation | per season plan |
| Artwork | post | post | `#gallery`, image, medium, date, tools (AI disclosed) | as made |
| Page | page | page/Society/Private | — | rare |

## Film page anatomy (custom-film.hbs + body)
Cinematic cover · title · status (In production / Released + date) · Directed by Musashi Ide · Made in New York ·
logline (excerpt) · body: player (YouTube embed card) → Director's note → Behind the creation (paid section via
Ghost's public preview divider) → Related essays (automatic: shared tags) → related artwork (`#epNNN`).
Duration: write in the body facts until a custom field exists ("13 minutes").

## Mapping existing drafts on 33rd.ghost.io (to verify on the live site)
| Existing draft | Proposed treatment |
|---|---|
| Homepage Draft (page) | Text moves into theme settings and the About page; the page itself is no longer needed for the homepage. Keep it as draft, do not delete |
| About (page) | Keep slug `about`; merge with `preview_fixtures.json` About text after founder review |
| The 33RD Society (page) | Slug `society`, template Society |
| Private Sessions (page) | Slug `private`, template Private |
| The Weight of 33 (post) | Add `#film`, `#in-production`, `#ep001`; template Film; becomes `/films/the-weight-of-33/` |
| The Friday Promise (post) | Content unknown here. Review; likely Journal or Society letter |
| The Red Thread (post) | Journal, Symbolism; `#ep010` |
Existing custom HTML cards in these drafts may carry inline CSS from the earlier design. Remove inline
styling when moving to the theme so the design system applies consistently.

## Newsletter
One newsletter, "33RD", sending to free and paid members with segment-specific posts.
Email design: Ghost's email settings with serif headings, ivory background off, crimson accent.
No email is sent without founder approval.
