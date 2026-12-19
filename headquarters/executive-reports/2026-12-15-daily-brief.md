# Daily Executive Brief: 2026-12-15 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-15T22:45Z (`corp.py validate` OK)
- Editorial meeting EB-20261215 (`headquarters/editorial/meetings/20261215/briefing.md`)
- Task registry
- Git log for the last 24 hours
- Approval queue
- Ledger

## Top 3

1. **No topic was selected at today's editorial board, EB-20261215.**
   - The board reviewed 16 NYW and 15 BZA proposals. There were 8 independent evaluations and a QA debate on the top 12, and both EIC rebuttals were heard.
   - No proposal reached 65 points without a hard-control flag. No handoff tasks were created.
   - The top-ranked proposal was BZA-01, Oracle Q2 FY27 (67.8). It was escalated because it carries the legal and sensitive flags.
   - QA vetoed NYW-01, the cannabis "Day One" piece. Its premise rests on a 2022 story and is out of date.
2. **The board still cannot reach primary sources. This is now the main constraint on the editorial pipeline.**
   - For a second day, no December primary source was retrieved.
   - The agents cannot reach the BOJ or Oracle hosts, and every URL in today's proposals is unverified.
   - The same themes keep returning in the proposals: Oracle, Tankan, BOJ, Micron and the Empire State survey.
3. **Production has not moved.**
   - 8 production tasks are queued and none has been dispatched.
   - T-20261212-001 is still stalled at child .01, which department 02 has blocked on source access.
   - 33RD made no progress today. It is waiting on the founder's Step 1 in Ghost Admin and on approval 33-A-004.

## Shipped (last 24h)

| Commit | What |
|---|---|
| 11f821a | Daily executive brief 2026-12-14 |
| aa17723…d3d305d | 21: editorial meeting 20261215 (no selection) |

## Production task progress

Task counts: 1 in_progress, 1 blocked, 8 queued, 16 draft. Nothing changed today.

| Task | Status | Note |
|---|---|---|
| T-20261212-001 (NYW end-to-end test) | in_progress | Child .01 is blocked at 02 on primary-source access. Children .02 to .16 are drafts. |
| T-20261212-002 to 005 | queued | Selected 12-12; not dispatched |
| T-20261213-001, 002 | queued | Selected 12-13; not dispatched. T-20261213-001 overlaps T-20261214-001 (both cover the Tankan). |
| T-20261214-001, 002 | queued | Selected 12-14; not dispatched |
| T-20261212-006 (LinkedIn pilot) | draft | |

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| 02, 21, T-20261214-001 | Primary-source hosts are unreachable: BOJ, Oracle investor relations / SEC, and others | Allow a short list of official hosts on the environment (proposal below) |
| 00 / 33RD | Ghost settings and routes need staff access in Ghost Admin | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 have not started | Retry when usage allows |
| 00 | Letter 001: Dear-Zendesk.md has not been provided | Upload the file |

## Decisions needed

1. **Source access (recommended).**
   - Allow a short list of official hosts on the cloud environment, for example www.boj.or.jp, www.sec.gov, investor.oracle.com, www.newyorkfed.org and dps.ny.gov.
   - These are read-only official sources. Allowing them unblocks 02, the editorial board and T-20261214-001.
2. **BZA-01 Oracle (optional).** Approve or reject despite the flag.
   - The piece may only be written after reading Oracle's own Q2 FY27 release or 8-K.
   - The RPO baseline must be Oracle's own $664B, not the $638B figure.
   - The same topic was escalated on 12-14. One decision covers both days.
3. **Dispatch.**
   - Release T-20261214-001 and T-20261214-002 for production, or hold them.
   - Merge or cancel T-20261213-001, which overlaps T-20261214-001.
   - Decide what to do with the older queued tasks, T-20261212-002 to 005.
4. **Escalated topics from 12-14.** BZA-04 (the title must be corrected), BZA-02 (hold until the BOJ decision on 18 Dec) and NYW-02.
5. **Approval queue.** 6 items are pending: A-20261212-001 to 004 and A-20261213-001 to 002.
6. **33RD.**
   - Founder does runbook Step 1, then approves 33-A-004.
   - Decide whether to make the Runway video (~300 credits).
   - Regenerate the Admin API key after the go-live.

## Spend

Actual USD 0.00 against an estimated USD 0.00. No paid API calls today.

## Tomorrow

- Daily Editorial Board.
- BOJ decision on 17 and 18 Dec. The BZA BOJ pieces publish only after it.
- Micron results.
