# Information architecture
v1 · 2026-12-13 · Implemented in `theme/` and `theme/routes.yaml`; verified on a local Ghost 6.83.

## Site map
| URL | Source | Template | Shown in navigation | Launch state |
|---|---|---|---|---|
| `/` | theme | `home.hbs` | logo | Launch |
| `/journal/` | collection, all posts except films and gallery | `index.hbs` | Journal | Launch |
| `/journal/{slug}/` | post | `post.hbs` | — | Launch |
| `/films/` | collection `tag:hash-film` | `films.hbs` | Films | Launch (EP001 marked In production) |
| `/films/{slug}/` | post with template "Film" | `custom-film.hbs` | — | Launch |
| `/gallery/` | collection `tag:hash-gallery` | `gallery.hbs` | **hidden until ≥ 6 works exist** | Later |
| `/society/` | page, template "Society" | `custom-society.hbs` | Society | Launch when Stripe is connected; until then free sign-up only |
| `/private/` | page, template "Private" | `custom-private.hbs` | Private | Launch after the request channel exists |
| `/about/` | page | `page.hbs` | About | Launch after founder bio |
| `/objects/` | — | — | not built | After products exist |
| `/topic/{slug}/` | tag archive | `tag.hbs` | via Journal topic list | Launch |
| `/author/{slug}/` | author | `author.hbs` | — | Launch |
| 404 | — | `error.hbs` | — | Launch |

Primary navigation (Ghost Admin > Settings > Navigation): Journal, Films, Society, Private, About.
Secondary (footer): Journal, Films, The 33RD Society, Private Sessions, About.
Gallery and Objects are added to navigation only when they have real content.

## Homepage composition (top to bottom)
| # | Section | Data | Appears when |
|---|---|---|---|
| 01 | Hero visual | `@site.cover_image` or hero video (theme setting) | always |
| 02 | Founder statement | theme setting `founder_statement` + fixed text | always |
| 03 | Featured film | newest post tagged `#film` | a film post exists |
| 04 | Selected journal | 4 newest posts excluding films, gallery, brief | posts exist |
| 05 | Intelligence Brief | 3 newest posts tagged `intelligence-brief` | briefs exist |
| 06 | Gallery strip | 5 newest `#gallery` posts | works exist |
| 07 | The 33RD Society | Ghost tiers (`{{#get "tiers"}}`) | setting `show_society` and members enabled |
| 08 | Private Sessions | fixed text | setting `show_private_sessions` |
| 09 | About Musashi Ide | fixed text | always |
| 10 | Footer | navigation | always |
Sections never render empty. Scale alternates (full bleed, offset text, cinematic band, asymmetric grid,
dark room, white room, quiet text) so the page reads as an exhibition, not a grid of equal cards.

## Tags (content model)
| Tag | Type | Purpose |
|---|---|---|
| Intelligence, Consciousness, Symbolism, The Unknown, Creation, Studio Diary | public | Journal sections; first tag = primary section |
| Intelligence Brief (`intelligence-brief`) | public | Weekly brief; drives homepage section 05 |
| AI Experiments, Claude Code, AI Agents, Enterprise AI, … | public, secondary | Sub-topics; never primary |
| `#film` | internal | Moves a post to `/films/` |
| `#in-production` | internal | Shows "In production"; remove at release |
| `#gallery` | internal | Moves a post to `/gallery/` |
| `#ep001` … `#ep010` | internal | Links essays, artwork and films of one episode |

## Access levels
| Content | Visibility |
|---|---|
| Selected essays, public films, public research samples | Public |
| Intelligence Brief (archive), exclusive essays, Studio Diary, Behind the Creation, unreleased artwork | Paid members (Ghost post visibility "Paid-members only") |
| Comments | Paid members (Settings > Membership > Commenting) |
Paywall verified locally: an anonymous request to a paid post does not contain its body.

## Ghost standard features vs additional development
| Need | Standard Ghost | Additional work |
|---|---|---|
| Free and paid membership, Portal sign-up, account | Yes | — |
| Tiers with monthly/yearly prices, benefits list | Yes (requires Stripe for paid) | — |
| Paid-only posts, comments for paid members | Yes | — |
| Newsletter to free/paid segments | Yes | Newsletter design via Ghost's email settings |
| Custom homepage, film pages, society page | Theme (done) | — |
| Collections `/journal/`, `/films/` | routes.yaml (done) | Upload in Labs |
| Membership number, card with number | No | Webhook + small service, see membership_architecture.md |
| Founding 33 status | Partially (manual label) | Same service |
| Calendly booking, Stripe one-off payment for Private | No | External links; no Ghost code |
| Objects shop | No native shop | External store or Stripe Payment Links; see objects doc |
