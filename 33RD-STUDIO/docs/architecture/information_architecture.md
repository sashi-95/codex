# Information architecture
v2 · 2026-12-13 · Implemented in theme v0.2; verified on a local Ghost 6.83 loaded with the live drafts.

## v0.2 (supersedes the tables below where they differ)
Follows the founder's live pages and the 2026-12-13 architecture decision.

| URL | Source | Template |
|---|---|---|
| `/` | theme | `home.hbs`: hero (theme settings) · current issue (featured post) · three journal threads (tag descriptions) · film (if `#film`) · gallery (if `#gallery`) · Society (page excerpt + Ghost tiers) · Collaborations (page excerpt) · Private (page excerpt) |
| `/journal/`, `/journal/{slug}/` | posts | `index.hbs`, `post.hbs` |
| `/the-33rd-society/` | page | `page-the-33rd-society.hbs` (automatic by slug) |
| `/collaborations/` | page | `page.hbs` |
| `/private-sessions/` | page | `page-private-sessions.hbs` (automatic by slug) |
| `/musashi-ide/` | page (About) | `page.hbs` |
| `/welcome/` | page (after sign-up) | `page.hbs` |
| `/33rd/` | the founder's hand-built homepage, kept as a backup page | `page.hbs` |

Navigation: Journal · Collaborations · Society · Private · About. The founder's `/about/` default page is replaced by `/musashi-ide/`.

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
