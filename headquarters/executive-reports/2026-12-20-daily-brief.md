# Daily Executive Brief: 2026-12-20 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-20T22:45Z (validate OK)
- Editorial meeting EB-20261220 (`headquarters/editorial/meetings/20261220/briefing.md`)
- Task registry
- Git log for the last 24h
- Approval queue and ledger

## Top 3

1. **No task has been dispatched since 12-12, eight days ago.** The production queue holds 23 tasks. Of those, 9 rest on verified sources and could be dispatched today. Two decisions are needed to unblock them, and both have been open for 5 days.
2. **Today's board (EB-20261220) selected 3 NY WATCH topics.** QA checked the figures for the first two against the OSC reports.
   - **NYW-01: utility delivery costs** (72.2), task T-20261220-001. Delivery costs rose 71% for electricity and 77% for gas between 2015 and 2025. NYW-02 becomes a segment of this piece.
   - **NYW-03: health premiums** (68.2), task T-20261220-002. Premiums are $10,913 for single cover and $29,752 for family cover. NYW-04 becomes a segment of this piece.
   - **NYW-13** (67.2), task T-20261220-003. Conditional: the report PDFs must be opened first.
3. **BIZ ATLAS has had no verified sources for 8 days.** In every meeting report, department 21 names source access as the single biggest lever.

## Shipped (last 24h)

| Commit | What |
|---|---|
| cb5bdfd | Daily executive brief 2026-12-19 |
| 4b620eb…19a523b | 21: editorial meeting 20261220, 3 tasks queued |

## Production task progress

Task counts: 1 in_progress, 1 blocked, 23 queued, 16 draft.

### Ready to dispatch (9)

All of these rest on verified or single primary sources:
- T-20261216-001
- T-20261216-002
- T-20261217-001
- T-20261217-002
- T-20261218-001
- T-20261218-002
- T-20261218-003
- T-20261220-001
- T-20261220-002

Before publication, the OSC figures must be confirmed against the report PDFs. Today only the press-release pages could be opened.

### Rest of the queue

The triage in `2026-12-18-daily-brief.md` still applies.
- **Fix, then dispatch:** T-20261216-004 and T-20261217-004.
- **Hold:** T-20261217-003, T-20261219-001, T-20261220-003, the Oracle tasks and the Tankan task.
- **Merge or cancel:** the 12-12 and 12-13 leftovers.

### Recommendation

Dispatch in two waves:
- **Wave 1, the oldest:** T-20261216-001, T-20261216-002, T-20261217-001, T-20261217-002.
- **Wave 2:** the remaining 5 ready tasks.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| BIZ ATLAS (02, 21, BZA tasks) | Primary-source hosts are unreachable (8th day) | Allow on the environment: www.boj.or.jp, www.sec.gov, investor.oracle.com, pr.tsmc.com, www.customs.go.jp, www.fsa.go.jp, newsroom.accenture.com, about.nike.com, www.census.gov |
| NYW report PDFs | OSC PDFs cannot be read; only press pages open | Check after access is widened |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 not started; Letter 001 file missing | Retry the sessions; upload the letter |

## Process notes

- The budget control worked as designed. NYW-09 was escalated because it included $15 of optional paid B-roll, above the USD 0 limit. The rebuttal removed that B-roll.
- The board caught two outdated premises before scoring:
  - BZA-07: the FedEx Freight spin-off was already completed on 1 Jun 2026.
  - NYW-05: the title rounded 49% to "half".

## Decisions needed

1. **Source access.** Approve the allowlist request.
2. **Dispatch.** Approve the 9 ready tasks, in 2 waves.
3. **Optional.** BZA-01 Carnival (60.7, escalated as legal/sensitive).
4. **Approval queue.** 6 items are pending: A-20261212-001 to 004 and A-20261213-001 to 002.
5. **33RD.**
   - Runbook Step 1, then 33-A-004.
   - The Runway video (about 300 credits).
   - Regenerate the Admin API key afterwards.

## Spend

Actual USD 0.00 against an estimated USD 0.00. No paid API calls today.

## Tomorrow

- Daily Editorial Board (Monday).
