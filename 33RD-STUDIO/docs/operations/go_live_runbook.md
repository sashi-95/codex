# Go-live runbook: 33rd.ghost.io → theme thirtythird (site stays private)
v1 · 2026-12-13 · The full sequence was rehearsed on a local Ghost 6.83 reproducing the live state, rollback included.

There are two separate switches. **This runbook covers only A.**
- **A. Private go-live.** Theme active, content published behind the site password. Reversible in minutes. Needs approval 33-A-004.
- **B. Public launch.** Turn off private mode. Separate approval (33-A-006) and the pre-launch list at the end.

## Already done (2026-12-13, Admin API, nothing published)
- Read-only audit and JSON backups: `backups/live-*` (git-ignored). The homepage page is archived in `06_ARCHIVE/live-homepage-20261213/`,
  the live routes in `06_ARCHIVE/live-routes-20261213/routes.yaml`.
- Applied `migration_map.json`: 4 tags with descriptions, tags on 4 posts, *The Weight of 33* featured and given an excerpt,
  excerpts on Society, Collaborations and Private, membership corrections on Society and Welcome. All items are still drafts.
- Tiers: Free → **Observer**, "33RD" $5 → **Access $9/$99**, new **Society $33/$333**. Stripe is still disconnected, so nothing can be bought.
- Theme `thirtythird-0.2.2` uploaded. **Not active.** The active theme is still `source`.

## Step 1: Founder in Ghost Admin (about 10 minutes; staff login needed, integration keys get 403 here)
1. Settings → Advanced → Import/Export → **Export**. Keep the .json on your computer. It contains member data, so do not send it here.
2. Settings → General → Description: `An independent label by Musashi Ide. New York.`
3. Settings → Design & branding → Accent colour `#8A1824`. Publication cover: the forest image (the one kept in the draft
   "33RD — Homepage background · 1921 × 819"). Logo and icon, if they are ready.
4. Settings → Navigation. Primary: Journal `/journal/` · Collaborations `/collaborations/` · Society `/the-33rd-society/` ·
   Private `/private-sessions/` · About `/musashi-ide/`. Secondary: the same five items, labelled The 33RD Society and Private sessions.
5. Settings → Labs → Routes → **Download current routes** (should match the archived copy), then **Upload routes**:
   `33RD-STUDIO/theme/routes.yaml`.
   Until step 2 runs, `/journal/` uses the source theme, and posts move to `/journal/{slug}/`. Nothing is published yet, so no link breaks.

## Step 2: Claude, after approval 33-A-004
`python3 04_AUTOMATION/site/go_live_private.py --apply`
- Stops if the site is public, if Stripe is connected, or if the routes from step 1.5 are missing.
- Takes a fresh backup. Saves the previous statuses and theme to `backups/go_live_state.json`.
- Publishes (with no newsletter parameter, so no email is sent; the site has 0 members) the pages Musashi Ide, The 33RD Society,
  Collaborations, Private Sessions and Welcome, and the posts The Weight of 33, The Friday Promise, The Red Thread and
  The AI Gave the Right Answer.
- Moves `about` (Ghost default text) and `33rd` (the hand-built homepage) to draft. Both are kept.
- Sets the free tier welcome page to `/welcome/`. Activates `thirtythird-0.2.2`.

## Step 3: Check behind the password (founder and Claude)
- Home, the three journal threads, the Society tiers ("Paid enrollment is closed for now."), Collaborations, Private, About, Welcome.
- Portal: Sign in, and free sign-up as Observer with your own address. It could not be tested here, because the Portal script CDN is blocked.
- Phone and desktop. Safari as well.
- Theme settings (Design → Theme): hero texts, issue label, field note and footer line are pre-filled with your copy. Adjust there, never in code.

## Rollback (rehearsed)
`python3 04_AUTOMATION/site/go_live_private.py --rollback` restores the statuses, the welcome page URL and the previous theme (`source`).
Then the founder uploads `06_ARCHIVE/live-routes-20261213/routes.yaml` in Settings → Labs → Routes. Navigation can be set back by hand
(it was Home `/`, About `/about/`).

## Before switch B (public launch), not now
- Meta descriptions. Posts and some pages have no excerpt or meta description, so search snippets are empty.
- Newsletter sender name and address, and a members support address (currently `noreply`).
- Founding number registry (manual sheet plus a member label) ready before Society opens. Stripe connection (33-A-007) is separate.
- Remove the Coming soon draft or keep it as a draft. It uses Ghost's stock image.
- Decide whether every published post should become public at the same moment. Turning off private mode reveals all of them at once.
- The Collaborations inquiry route is X @33GateOrder (stated on the page). Private bookings are stated as closed. Both are consistent with the site.
