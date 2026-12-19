# Daily Executive Brief: 2026-12-16 (18:00 ET review)

Source: `corp.py status` at 2026-12-16T22:45Z (validate OK), editorial meeting EB-20261216 (`headquarters/editorial/meetings/20261216/briefing.md`), task registry, git log for the last 24h, approval queue and ledger.

## Top 3

1. **EB-20261216 selected 4 topics.** All four are queued and none has been dispatched.
   - NYW-01, The Borrowing Ceiling: NYC debt room shrinks from $45.1B to $24.9B (73.2), queued as T-20261216-001.
   - BZA-05, TSMC November revenue: NT$561.9B, up 63.5% year on year (69.0), queued as T-20261216-002.
   - BZA-10, The AI supply chain on one map (68.5), queued as T-20261216-003.
   - NYW-11, Rents up 5.8%, Manhattan prices down (66.3), queued as T-20261216-004.
2. **NY WATCH worked from primary sources it had actually opened, for the first time.** The proposer opened the Comptroller pages itself. BIZ ATLAS still could not open any primary source: every fetch from the Oracle, BOJ and SEC hosts failed.
3. **The production queue has grown to 12 tasks, and none of them is moving.** The pipeline is producing selections but no output. The queue needs a triage decision (proposal below).

## Shipped (last 24h)

| Commit | What |
|---|---|
| 6c89ca8 | Daily executive brief 2026-12-15 |
| 08e2090…a508fe2 | Department 21: editorial meeting 20261216, with 4 tasks queued |

## Production task progress

Task counts: 1 in_progress, 1 blocked, 12 queued, 16 draft. No task has been dispatched since 12-12.

### Proposed triage of the 12 queued tasks

This is a CEO recommendation. Nothing has been changed yet.

| Task | Topic | Recommendation | Why |
|---|---|---|---|
| T-20261216-001 | NYC debt capacity | **Dispatch first** | Verified primary source (Comptroller FY2027 report). Low cost (est. $0.6). |
| T-20261216-002 | TSMC November revenue | **Dispatch** | QA confirmed the core figures through search. The only source is the TSMC 6-K. |
| T-20261216-004 | NYC rents vs Manhattan prices | **Dispatch after re-angle** | QA flagged that it repeats a 12-12 lane. Each figure needs its geography stated. |
| T-20261216-003 | AI supply chain map | Hold | Depends on Oracle figures that are not yet read from Oracle's own release. |
| T-20261214-002 | State cash report (Oct) | Merge into T-20261216-001, or cancel | Same Comptroller and fiscal lane. QA said to produce one cash-report piece. |
| T-20261214-001 | Tankan actuals | Hold | Needs the BOJ release, and the BOJ host is unreachable. |
| T-20261213-001 | Tankan Monday (preview) | Cancel | The release has passed. Superseded by T-20261214-001. |
| T-20261213-002 | Backlog Board | Merge into T-20261216-003, or cancel | Same Oracle backlog theme. |
| T-20261212-002 to 005 | 12-12 selections | Review for staleness, then cancel or re-date | Four days old with no dispatch. |

Under this triage, the active queue shrinks to 3 tasks to dispatch and 3 to hold. Every cancellation or merge goes through `corp.py` and only on your word.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| 02, 21 BZA desk, T-20261214-001, T-20261216-003 | BOJ, Oracle IR and SEC are unreachable | Allow a short list of official hosts on the environment (www.boj.or.jp, www.sec.gov, investor.oracle.com, www.newyorkfed.org) |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 in Ghost Admin |
| 00 | Sessions 16, 17, 19 and 20 not started | Retry when usage allows |
| 00 | Letter 001: Dear-Zendesk.md not provided | Upload the file |

## Process notes

- **Oracle RPO.** Outlets now report Q2 FY27 RPO of $638B, down from $664B. This is still unconfirmed from Oracle's own release. No Oracle figure enters the claim ledger until that release is read.
- **Veto rights.** The localization director raised a "veto" on NYW-09. The config gives veto to QA only. The veto had no effect today, because NYW-09 was far below the bar. I recommend that 21 remind board agents of the veto rule.

## Decisions needed

1. **Dispatch.** Approve dispatch of T-20261216-001, T-20261216-002 and T-20261216-004 (re-angled), and approve the triage above.
2. **Source access.** Approve the official-host allowlist request. This is the main structural fix.
3. **Optional editorial calls.**
   - NYW-03, the storefront vacancy dashboard (escalated, sensitive).
   - Accenture and Nike earnings on 17 Dec: publish either before or after the results, not both.
   - BZA-01 Oracle, still open from 12-14 and 12-15.
4. **Approval queue.** 6 pending: A-20261212-001 to 004 and A-20261213-001 to 002.
5. **33RD.** Runbook Step 1, then 33-A-004. Runway video (~300 credits). Regenerate the Admin API key afterward.

## Spend

Actual USD 0.00 against estimated USD 0.00. No paid API calls today. The model estimates for today's 4 selected topics total about USD 12.

## Tomorrow

- Daily Editorial Board.
- Accenture and Nike results (17 Dec).
- BOJ decision on 17 and 18 Dec. BZA BOJ pieces publish only after it.
