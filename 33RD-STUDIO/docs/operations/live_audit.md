# Live audit: 33rd.ghost.io

## Pass 1: public side (2026-12-13, Content API, read only)
Method: Content API key (read-only, published content only) plus public endpoints. Drafts, the active theme,
Stripe and newsletter settings are **not** visible with this key. A second pass needs an Admin API key.
Raw JSON: `backups/live-content-20261213/` (git-ignored).

| Item | Live state | Note |
|---|---|---|
| Ghost | 6.83, Publisher plan (founder) | Same version as the local QA install |
| Access | Private mode (password) | `/` redirects to `/private/`. Nothing is public yet |
| Site description | "Independent research on AI, enterprise transformation, and intelligent systems." | Old positioning. Replace with the label line |
| Cover image | Ghost default (static.ghost.org) | Remove or replace with the forest image |
| Accent | #626262 | Theme expects Deep Crimson #8A1824 |
| Navigation | Home, About · secondary: Sign up | |
| Members | Enabled · support address `noreply` | Set a real support address before launch |
| Published posts | 0 | |
| Published pages | `33rd` (17:32 ET, 2026-12-13) and `about` (Ghost default text "About this site") | |
| Tiers | Free · "33RD" **$5 / month, $50 / year USD**, no benefits, no description | |

### The `33rd` page (founder's hand-built homepage, published 2026-12-13 17:32 ET)
Sections: label line · Issue 001 *The Weight of 33* (poem/number framing, field note) · Journal "three threads"
(Intelligence Brief, Consciousness & symbols, Film studies) · **The 33RD Society** (Access $9/mo or $99/yr;
Founding 33 $33/mo or $333/yr with a permanent member number, monthly session and a vote, 33 seats; "Enrollment closed")
· **Collaborations** "33RD ×" (Project 001 in preparation) · Private sessions (90 min, US$3,000, EN/JA, weekends online,
preview only) · footer.

This page is newer than the theme design in this repository and is treated as the founder's current intent.
It was not changed.

### Conflicts to resolve (founder decision)
1. **Three different prices.** The page has $9 + $33 tiers. Ghost has $5/$50. The repository design has a single $33/$330 Member tier.
   Whatever is chosen, the Ghost tier must match the page before Portal is opened.
2. **Founding 33 benefits are not implemented yet.** The permanent member number and the monthly session are listed.
   "Enrollment closed" keeps them unsellable for now, which is correct. They must stay closed until
   `docs/membership/membership_architecture.md` option A or B is built and tested.
3. **Collaborations** is a new section, not in the theme's information architecture. The theme can host it as a page
   (custom-private style) once confirmed.
4. **Private** is $3,000 / 90 min, consistent with the repository. The page also adds "weekends online".
5. **Homepage approach.** The founder built the home as a Ghost page. The theme's `home.hbs` builds the home from posts and tags.
   Options: (a) keep the page and route `/` to it, or (b) move its copy into the theme sections. Do not activate the theme
   until this is decided, or the hand-built page stops being the homepage.
6. The `about` page still shows Ghost's default text and is published (behind the site password).

## Pass 2: admin side (2026-12-13 22:54Z, Admin API integration "33RD Studio", read only)
Raw JSON: `backups/live-20261213T225424Z/` (git-ignored). Integration keys get 403 on `/themes/` and `/db/`.
The full .json export still has to be made by the founder in Admin (Settings → Advanced → Import/Export).

| Setting | Value |
|---|---|
| Active theme | `source` (Ghost default). The `33rd` page hides Source's header/footer with CSS inside an HTML card (`body:has(#label33)`) |
| Private mode | on |
| Stripe | not connected · paid members disabled · Portal plans: free only, Portal button off |
| Members | 0 · signup open to all · support address `noreply` |
| Newsletter | "33RD", active, no sender email set |
| Offers | 0 · comments: all members · default visibility public |

| Type | Slug | Status | Words | Note |
|---|---|---|---|---|
| page | `33rd` | published | 456 | Hand-built homepage (see pass 1) |
| page | `about` | published | 154 | Ghost default text. Superseded by `musashi-ide` |
| page | `musashi-ide` | draft | 143 | Founder's About |
| page | `the-33rd-society` | draft | 180 | Observer free · Access US$9 · Founding 33. Enrollment closed |
| page | `collaborations` | draft | 195 | "33RD ×", by inquiry |
| page | `private-sessions` | draft | 150 | US$3,000 · 90 min · weekends online · EN/JA |
| page | `welcome` | draft | 154 | Post-signup welcome |
| post | `the-weight-of-33` | draft | 310 | Field Notes 001 |
| post | `the-friday-promise` | draft | 208 | Intelligence Brief 001 |
| post | `the-red-thread` | draft | 174 | Film Study 001, storyboard |
| post | `the-ai-gave-the-right-answer-the-user-was-still-stuck` | draft | 423 | Essay |
| post | `coming-soon` | draft | 25 | Ghost default feature image |
| post | `33rd-homepage-background-1921-x-819-keep-as-draft` | draft | 0 | Holds the homepage background image (1921×819) |

### Consequences for the theme (not yet applied)
- The live drafts are the founder's current copy. The repository's preview fixtures are only stand-ins and are never pushed to the live site.
- Navigation intent: Journal · Collaborations · Society · Private · About (`/musashi-ide/`).
- Nothing is purchasable: Stripe is not connected. Pricing and the Ghost tier ($5/$50) must be decided before Stripe is connected.
- The theme `thirtythird` has not been uploaded. It will first be adapted to this structure, then uploaded. Activation needs approval 33-A-004.

## Changes applied, 2026-12-13 23:11Z
`apply_migration_live.py --apply`. The before/after state is in `backups/live-20261213T231055Z` and `live-20261213T231127Z`.
A diff check confirmed that only the mapped fields and the two membership corrections changed. Every item is still a draft,
private mode is on, Stripe is off and the active theme is still `source`. Site settings returned 403 for the integration token,
so they are left to the founder (`go_live_runbook.md` step 1). Theme `thirtythird-0.2.2` is uploaded and not active.
