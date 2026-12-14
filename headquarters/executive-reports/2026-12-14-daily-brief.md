# Daily Executive Brief: 2026-12-14 (18:00 ET review)

Source: `corp.py status` at 2026-12-14T22:45Z (validate OK), editorial meeting EB-20261214 (`headquarters/editorial/meetings/20261214/briefing.md`), task registry, git log for the last 24h, approval queue and ledger.

## Top 3
1. **Editorial board EB-20261214 is complete.** It took 16 NYW and 16 BZA proposals, ran 8 independent evaluations, held a QA debate on the top 12 (0 vetoes) and heard both rebuttals. It selected:
   - **BZA-20261214-01 "Tankan Day"** (73.8), queued as T-20261214-001.
   - **NYW-20261214-01 "Beating the Plan"** (68.4), the state cash report, queued as T-20261214-002.

   Both are queued but not dispatched, because auto_dispatch is false. NY WATCH has a selected topic again after none on 12-13.
2. **The 33RD Ghost site is ready for a private go-live, waiting on the founder.**
   - The live migration is applied, but every item is still a draft. Tiers are Observer, Access $9/$99 and Society $33/$333.
   - Theme 0.2.2 is uploaded to the live site but not active.
   - The go-live and rollback scripts were rehearsed on a local Ghost.
   - The runbook is `33RD-STUDIO/docs/operations/go_live_runbook.md`.
   - The site stays in private mode and Stripe is off.
3. **Sessions are organised into categories.** 25 cloud sessions carry category tags (cat-1 to cat-4, cat-9) under 00. The map is `docs/architecture/session-map.md`.

## Shipped (last 24h)
| Commit | What |
|---|---|
| 252ff5b, 05a8cad, 4a47b0a | 33RD live audit and backup (read only) |
| 5b04a36 | 33RD theme v0.2 (content from Ghost; new membership structure) |
| 08ba4e6 | 33RD live migration applied (drafts, private); theme 0.2.2 uploaded; go-live runbook and scripts |
| 756efdd, d3c27cc | 33RD label film 001 brief, Runway prompts, one key frame (6 Runway credits) |
| 40fb5ec | Session map and category tags |
| 082a43c…bde5755 | 21: editorial meeting 20261214, with 2 tasks queued |

## Production task progress
| Task | Status | Note |
|---|---|---|
| T-20261212-001 (NYW end-to-end test) | in_progress | Child .01 is blocked at 02 on primary-source access. Children .02 to .16 are drafts waiting on .01. |
| T-20261212-002 to 005 | queued | 12-12 selections; not dispatched |
| T-20261212-006 (LinkedIn pilot) | draft | |
| T-20261213-001, 002 | queued | 12-13 selections (Tankan Monday, Backlog Board); not dispatched |
| T-20261214-001, 002 | queued | Today's selections; not dispatched |

**Overlap.** T-20261213-001 ("Tankan Monday", a preview) and T-20261214-001 ("Tankan Day", the actuals) cover the same release. They should be merged into one piece, with the preview folded into the actuals piece or cancelled.

**Backlog.** 8 production tasks are queued and none has been dispatched. The editorial pipeline is selecting faster than it produces.

## Blocked
| Owner | Blocker | Ask |
|---|---|---|
| 02 Research: T-20261212-001.01 | Primary-source access (search-level intel only) | Allow the official source hosts, or accept a search-level brief with a disclaimer |
| 21 / T-20261214-001 | BOJ host unreachable, so no December Tankan figure is in hand | Allow www.boj.or.jp on the environment, or have the founder supply the release |
| 00 / 33RD | Ghost settings and routes need staff access (403 for the integration) | Founder does runbook Step 1 in Ghost Admin |
| 00 | Sessions 16, 17, 19 and 20 not started | Retry when usage allows |
| 00 | Letter 001: Dear-Zendesk.md not provided | Upload the file |

## Decisions needed
1. **Escalated topics from today (approve with conditions, or reject):**
   - BZA-03 Oracle results (69.5). Reports after today's close. The RPO baseline is $664B from Oracle's own release.
   - BZA-04 Ichibanya/KKR tender (67.0). The title must be fixed: the 873-yen buyback is Ichibanya's, not KKR's.
   - BZA-02 BOJ meeting 17-18 Dec (63.3). The rebuttal proposes holding it until the decision.
   - NYW-02 congestion pricing (63.2). The unverified ~$1B figure has been dropped.
2. **Dispatch:** release T-20261214-001 and 002 for production, and decide on the Tankan overlap with T-20261213-001.
3. **Approval queue (6 pending):** A-20261212-001 to 004 and A-20261213-001 to 002.
4. **33RD:**
   - Do runbook Step 1 in Ghost Admin, then approve 33-A-004 to run the private go-live.
   - Review the Runway key frame, then decide on the 10 s video (~300 credits).
   - Regenerate the Admin API key once the go-live is done.

## Spend
Actual USD 0.00 against estimated USD 0.00 in the ledger. Runway used 6 credits of the prepaid balance for one key frame (authorization 33-A-012), with no new charge. No other paid API calls.

## Tomorrow
- Daily Editorial Board.
- If BZA-02 is held: the BOJ decision on 17-18 Dec.
- 33RD go-live, once Step 1 is done and 33-A-004 is approved.
