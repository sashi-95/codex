# Daily Executive Brief: 2026-12-18 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-18T22:45Z (validate OK)
- Editorial meeting EB-20261218 (`headquarters/editorial/meetings/20261218/briefing.md`)
- Task registry
- Git log for the last 24h
- Approval queue and ledger

## Top 3

1. **The pipeline has stalled.** The production queue holds 19 tasks, and none has been dispatched since 12-12. Seven days of selections have produced no output. Both unblocking decisions date from 12-15 and 12-16 and are still open:
   - Approve source access.
   - Approve the triage and dispatch plan.
2. **EB-20261218 selected 3 NY WATCH topics.** Only these 3 cleared the bar. All three rest on verified Comptroller or state sources.
   - NYW-05, the hotel industry: 84.1% occupancy, $333.71 a night (70.4). Queued as T-20261218-001.
   - NYW-03, NYC school enrollment down 21,793 (68.4). Queued as T-20261218-002.
   - NYW-01, no minimum-wage raise on 1 Jan (65.0). Queued as T-20261218-003.
3. **BIZ ATLAS has had no verified sources for 6 days.** The board could not find the BOJ's 18 Dec decision or the Accenture and Nike results, so every BZA piece on these events stays held.

## Shipped (last 24h)

| Commit | What |
|---|---|
| dfe1298 | Daily executive brief 2026-12-17 |
| 857408d, d73d2d7 | 21: editorial meeting 20261218, 3 tasks queued |

## Production task progress

Task counts: 1 in_progress, 1 blocked, 19 queued, 16 draft.

### Triage proposal (updated)

This is the CEO's recommendation. No task state has been changed.

**Dispatch now (7).** Each has a verified or single primary source.

| Task | Topic |
|---|---|
| T-20261216-001 | NYC debt capacity |
| T-20261216-002 | TSMC November revenue (6-K) |
| T-20261217-001 | Wall Street's tax bill, as a sidebar |
| T-20261217-002 | Retail sales, nominal vs real |
| T-20261218-001 | Hotel industry |
| T-20261218-002 | School enrollment. Trace 21,793 to its table, and show 81,506 in a separate panel |
| T-20261218-003 | Minimum wage. The trigger is a jobs measure; the 1 March raise is pending the Legislature |

**Fix, then dispatch (2).**
- T-20261216-004 (rents): re-angle.
- T-20261217-004 (housing): re-base on NYW-04.

**Hold.**
- T-20261217-003: hold until the Comptroller's scenarios report is read.
- T-20261216-003 and T-20261213-002 (Oracle): hold.
- T-20261214-001 (Tankan): hold.

**Merge or cancel.**
- T-20261214-002: merge into T-20261216-001.
- T-20261213-001: cancel.
- T-20261212-002 to 005: review for staleness.

**Capacity note.** Seven dispatches in one day would fan out to many department sessions. If you prefer, dispatch them in two waves of 3 and 4.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| BIZ ATLAS (02, 21, BZA tasks) | Primary-source hosts are unreachable (6th day) | Allow on the environment: www.boj.or.jp, www.sec.gov, investor.oracle.com, pr.tsmc.com, www.customs.go.jp, www.fsa.go.jp, newsroom.accenture.com, about.nike.com |
| NY WATCH (partly) | The dol.ny.gov, governor.ny.gov, nyc.gov, mta.info and council.nyc.gov hosts are unresolved | Optional: add them to the same request |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 not started; Letter 001 file missing | Retry the sessions; upload the letter file |

## Decisions needed

1. **Source access.** Approve the host list above. This is the main fix: it unblocks BIZ ATLAS and the held tasks.
2. **Triage and dispatch.** Approve the plan above, in one wave or two, or name the rows to change.
3. **Optional editorial calls.** BZA-01 (BOJ decision, held until the outcome is sourced), BZA-06 (governance code, legal flag), NYW-09 (sensitive).
4. **Approval queue.** 6 items pending: A-20261212-001 to 004 and A-20261213-001 to 002.
5. **33RD.** Runbook Step 1, then 33-A-004. Runway video (~300 credits). Regenerate the Admin API key afterwards.

## Spend

Actual USD 0.00 against an estimated USD 0.00. No paid API calls today.

## Tomorrow

- Daily Editorial Board (Saturday).
