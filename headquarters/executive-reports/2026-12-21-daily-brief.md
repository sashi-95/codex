# Daily Executive Brief: 2026-12-21 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-21T22:45Z (validate OK)
- Editorial meeting EB-20261221 (`headquarters/editorial/meetings/20261221/briefing.md`)
- Task registry
- Git log for the last 24h
- Approval queue
- Ledger

## Top 3

1. **EB-20261221 selected nothing.** No topic reached 65 points without a hard-control flag.
   - Most NY WATCH proposals repeated yesterday's selections: utility costs, health premiums, fare evasion and Lower Manhattan.
   - The NY WATCH EIC had only title-checked the previous minutes. Department 21 will now make it read them in full.
2. **NY WATCH is running out of reachable sources as well.**
   - osc.ny.gov is the only primary host the NY WATCH desk can reach, and its press releases are nearly used up.
   - comptroller.nyc.gov returns 403.
   - The nyc.gov, IBO, governor and MTA hosts do not resolve.
   - Until now the source-access problem only affected BIZ ATLAS. It now limits both brands.
3. **No task has been dispatched for 9 days.** The production queue holds 23 tasks. 9 of them rest on verified sources and are ready to dispatch.

## Shipped (last 24h)

| Commit | What |
|---|---|
| 291bb8b | Daily executive brief 2026-12-20 |
| 6d0d139…1c96507 | Department 21: editorial meeting 20261221, no selection |

## Production task progress

Unchanged since 12-20: 1 in progress, 1 blocked, 23 queued, 16 draft.

Ready to dispatch (9):
- T-20261216-001, T-20261216-002
- T-20261217-001, T-20261217-002
- T-20261218-001, T-20261218-002, T-20261218-003
- T-20261220-001, T-20261220-002

The rest of the triage stands as written in `2026-12-18-daily-brief.md` and `2026-12-20-daily-brief.md`.

## CEO assessment

This brief has carried the same two asks for 6 days: source access and dispatch. Meanwhile the board keeps running every day:
- Each meeting uses about 16 agent runs.
- It adds selections that cannot be produced, and on some days selects nothing at all.

The meetings have no paid-API spend, but they do use model and session capacity.

**Recommendation.** Pause the daily board, or cut it to one brand, until source access is decided. Then restart it with verified sourcing. I will not change the schedule without the founder's word.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| Both brands (02, 21, all tasks) | Primary-source hosts unreachable | Allow these hosts on the environment: www.boj.or.jp, www.sec.gov, investor.oracle.com, pr.tsmc.com, www.customs.go.jp, www.fsa.go.jp, newsroom.accenture.com, about.nike.com, www.census.gov, www.nyc.gov, ibo.nyc.gov, www.governor.ny.gov, new.mta.info, comptroller.nyc.gov |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 not started; Letter 001 file missing | Retry the sessions; upload the letter |

## Decisions needed

1. **Source access.** Approve the allowlist request for both brands.
2. **Dispatch.** Approve the 9 ready tasks, in 2 waves.
3. **Board cadence.** Choose one:
   - pause the board until item 1 is decided;
   - run it for one brand only;
   - keep it as it is.
4. **Optional, via `/approve-topic`:**
   - **BZA-03, NSK/NTN holding-company merger** (59.5, below the bar). QA verified it from NSK's own 20 Nov release: ratio 1 : 0.353, target date 1 Oct 2027.
   - **BZA-01, Micron FQ1 2027** (65.0, legal flag). The release figures are confirmed, but the "priced in" angle is unsupported.
5. **Approval queue.** 6 items pending: A-20261212-001 to 004 and A-20261213-001 to 002.
6. **33RD.**
   - Runbook Step 1, then 33-A-004.
   - The Runway video.
   - Regenerate the Admin API key.

## Spend

Actual USD 0.00 against estimated USD 0.00. No paid API calls today.

## Tomorrow

- Daily Editorial Board, unless it is paused.
