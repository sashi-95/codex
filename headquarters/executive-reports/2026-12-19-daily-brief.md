# Daily Executive Brief: 2026-12-19 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-19T22:45Z (validate OK)
- Editorial meeting EB-20261219 (`headquarters/editorial/meetings/20261219/briefing.md`)
- Task registry
- Git log for the last 24h
- Approval queue
- Ledger

## Top 3

1. **No task has been dispatched since 12-12.** The production queue now holds 20 tasks. The two decisions that would unblock it have been open since 12-15 and 12-16 (see Decisions 1 and 2).
2. **Today's board selected one topic, and it may not be producible.**
   - The board selected NYW-01, Census Vintage 2026 estimates for New York (67.2), queued as T-20261219-001.
   - QA found only the Vintage 2025 New York figure (20,002,427, +0.01%).
   - Production must hold until the Census table is opened and shows a 2026 figure for New York.
3. **Board output is falling and cadence is now in question.**
   - Selections over the last six meetings were 2, 0, 4, 4, 3 and 1.
   - All BZA sources have been unverified for 7 days.
   - NYW proposals keep citing the same two OSC releases.
   - Department 21 asks whether four topics a day is realistic.
   - My view: the bottleneck is source access and dispatch, not cadence. Keep the board's cap of 4 as a ceiling, and revisit it after access is fixed.

## Shipped (last 24h)

| Commit | What |
|---|---|
| aed792f | Daily executive brief 2026-12-18 |
| 25f2368…2dbdb62 | Department 21: editorial meeting 20261219, 1 task queued |

## Production task progress

Counts: 1 in_progress, 1 blocked, 20 queued, 16 draft.

The triage proposal in `2026-12-18-daily-brief.md` stands unchanged:
- Dispatch 7: T-20261216-001, T-20261216-002, T-20261217-001, T-20261217-002, T-20261218-001, T-20261218-002, T-20261218-003.
- Fix and then dispatch 2.
- Hold the rest, or merge or cancel them.

Add T-20261219-001 to the hold list until the Census figure is confirmed.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| BIZ ATLAS (02, 21, BZA tasks) | Primary-source hosts unreachable (7th day) | Allow on the environment: www.boj.or.jp, www.sec.gov, investor.oracle.com, pr.tsmc.com, www.customs.go.jp, www.fsa.go.jp, newsroom.accenture.com, about.nike.com. Add www.census.gov for NYW. |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 not started; Letter 001 file missing | Retry the sessions; upload the letter file |

## Process notes

- **Veto misuse, second occurrence this week.** The BZA EIC recorded a "veto" on NYW-12, but the configuration gives the veto to QA only. There was no effect, because NYW-12 scored far below the bar. Recommendation: department 21 adds a check that discards any veto not issued by QA.

## Decisions needed

1. **Source access.** Approve the allowlist request above. This is the structural fix.
2. **Dispatch.** Approve the 7-task dispatch, in one wave or two.
3. **Optional escalations.**
   - BZA-02, AstraZeneca–Rhythm (63.0, legal or sensitive).
   - NYW-03, Essential Plan (62.8, sensitive). QA says the "cliff after SFY 2028" framing may be wrong, because the 450,000 coverage loss already took effect on 1 Jul 2026.
4. **Approval queue.** 6 items pending: A-20261212-001 to 004 and A-20261213-001 to 002.
5. **33RD.**
   - Runbook Step 1, then 33-A-004.
   - The Runway video (about 300 credits).
   - Regenerate the Admin API key afterwards.

## Spend

Actual USD 0.00 against estimated USD 0.00. No paid API calls today.

## Tomorrow

- Daily Editorial Board (Sunday).
