# Outstanding issues
2026-12-13 · Each item: why it is open → how to close it.

| # | Issue | Why open | Resolution | Owner |
|---|---|---|---|---|
| 1 | Live Ghost not audited (Steps 1–2) | Host now allowed (2026-12-13, Ghost 6.83, private mode). Waiting for the Admin API key of a custom integration | Founder creates the integration; then run `04_AUTOMATION/site/live_audit.py`, Admin export, write `docs/operations/live_audit.md` | Founder + Claude |
| 2 | No backup taken (Step 3) | Same | `backup_procedure.md` from the founder's computer | Founder |
| 3 | Existing drafts (homepage, About, Society, Private, The Weight of 33, The Friday Promise, The Red Thread) not merged | Not readable from here | After audit, merge per `content_architecture.md` mapping; never overwrite without diff | Claude |
| 4 | Real brand images not integrated | Could not download | Upload the master forest image as Ghost cover image (≥ 2400 px); check thread sharpness at 375–1920 px; set Hero focus | Founder uploads, Claude checks |
| 5 | Logo file not integrated | Not available here | Send the logo (SVG preferred); replace the text wordmark in `partials/header.hbs` | Founder |
| 6 | About biography | Must come from the founder | Provide 2–4 sentences; replace the `[MUSASHI:` line | Founder |
| 7 | Meta descriptions on `/journal/`, `/films/`, tag pages | Ghost collections have no description field | Create pages `journal` and `films` (hidden from nav) and add `data: page.journal` / `data: page.films` to routes.yaml, or accept | Claude, next version |
| 8 | Paid-member view (card, comments) untested | Needs a signed-in paid member | Test on the live private site with a comped member | Claude |
| 9 | Portal and Stripe flow untested | Portal blocked here; Stripe not connected | Stripe test mode on the live site, then test purchase and cancellation | Founder approval |
| 10 | Ghost plan capabilities unknown | Public pricing sources disagree on which plan allows paid memberships and custom themes | Check Ghost Admin > Billing | Founder |
| 11 | Membership numbers | Not a Ghost feature | Option A manual for Founding 33; option B service later (`membership_architecture.md`) | Decision |
| 12 | Private Sessions request channel | No form or address exists | Choose form tool or email; set the link in the Private page (placeholder `private@33rd.example`) | Founder |
| 13 | Private Sessions terms | Business decision | Cancellation, refunds, confidentiality, recording | Founder |
| 14 | `package.json` author email placeholder | Personal email must not be published by me | Replace `contact@33rd.example` with a public studio address | Founder |
| 15 | Preview fixture copy | Written by Claude from the brief; needs approval; "The Number Did Not Find Me" says "I", so the founder must re-run the experiment himself | Founder review; re-run `04_AUTOMATION/experiments/derivation_freedom.py` | Founder |
| 16 | Safari/Firefox, real Japanese pages | Not available here | Run `tests/qa.js` with `webkit`/`firefox` locally; publish one JA page and recheck | Claude |
| 17 | Gallery and Objects | Nothing to show yet, by design | Add to navigation when real works and products exist | — |
| 18 | Weekly brief buffer | Capacity risk | Bank 8 briefs before launch | Founder |
