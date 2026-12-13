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

## Pass 2: admin side (pending Admin API key)
`04_AUTOMATION/site/live_audit.py` will capture drafts (the seven known drafts), settings, newsletters, offers and member count.
The full .json export is made by the founder in Admin (Settings → Advanced → Import/Export) and kept on their computer.
