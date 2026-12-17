# Daily Executive Brief: 2026-12-17 (18:00 ET review)

Sources:
- `corp.py status` at 2026-12-17T22:45Z (validate OK)
- Editorial meeting EB-20261217 (`headquarters/editorial/meetings/20261217/briefing.md`)
- Task registry
- Git log for the last 24 hours
- Approval queue and ledger

## Top 3

1. **EB-20261217 selected 4 NY WATCH topics and no BIZ ATLAS topic.** Every BZA source was still unverified, so no BZA topic reached 65.
   - NYW-09, Wall Street's tax bill (70.0), queued as T-20261217-001.
   - NYW-07, retail sales in nominal versus real terms (67.9), queued as T-20261217-002.
   - NYW-01, the Comptroller's scenario report (66.3), queued as T-20261217-003.
   - NYW-03, the housing cost burden (65.4), queued as T-20261217-004.
2. **Two of today's selections need correcting before production.**
   - **NYW-01:** the title calls this the Comptroller's "first" scenario stress test. That is false: the Comptroller's May 2026 AI report already modelled five scenarios. The December report has not been opened, so production is blocked until it is read.
   - **NYW-03:** QA and the EIC rebuttal agreed that NYW-04 (62.5, with verified figures) should lead the housing piece, and NYW-03 should become a segment within it. The "28 counties" claim is unconfirmed.
3. **The production queue now holds 16 tasks, and none has been dispatched since 12-12.** The editorial pipeline selects about 4 topics a day and finishes none.

## Shipped (last 24h)

| Commit | What |
|---|---|
| dc2b6d0 | Daily executive brief 2026-12-16 |
| 053d4de and earlier | Department 21: editorial meeting 20261217; 4 tasks queued |

## Production task progress

Task counts: 1 in_progress, 1 blocked, 16 queued, 16 draft.

### Triage proposal (updated with today's selections)

This is the CEO's recommendation. No task state has been changed yet.

| Task | Topic | Recommendation |
|---|---|---|
| T-20261216-001 | NYC debt capacity | **Dispatch** (verified primary source) |
| T-20261216-002 | TSMC November revenue | **Dispatch** (TSMC 6-K only) |
| T-20261217-001 | Wall Street's tax bill | **Dispatch as a sidebar.** It repeats Wall Street coverage from 12-13 and 12-16. Fold in NYW-14 as its chart segment. |
| T-20261217-002 | Retail sales, nominal versus real | **Dispatch** |
| T-20261216-004 | Rents versus Manhattan prices | Dispatch after a re-angle |
| T-20261217-004 | Housing cost burden | **Re-base on NYW-04**, with NYW-03 as a segment |
| T-20261217-003 | Comptroller scenarios | Hold until the December report is read. Drop the "first" hook. |
| T-20261214-002 | State cash report | Merge into T-20261216-001 |
| T-20261216-003, T-20261213-002 | AI supply chain / backlog | Hold, merged into one task, until Oracle's own release is read |
| T-20261214-001 | Tankan actuals | Hold until the BOJ host is reachable |
| T-20261213-001 | Tankan preview | Cancel (the release has passed) |
| T-20261212-002 to 005 | 12-12 selections | Review for staleness, then cancel or re-date |

The result would be 5 tasks dispatched, 1 re-based, about 4 held, and the rest merged or cancelled.

## Blocked

| Owner | Blocker | Ask |
|---|---|---|
| BIZ ATLAS (02, 21, BZA tasks) | Primary-source hosts unreachable for the 5th day | Allow these hosts on the environment: www.boj.or.jp, www.sec.gov, investor.oracle.com, pr.tsmc.com, www.customs.go.jp, newsroom.accenture.com, about.nike.com |
| NYW-01 | The NYC Comptroller's Dec 15–16 report returned 403 | Retry, or the founder supplies the PDF |
| 00 / 33RD | Ghost settings and routes need staff access | Founder does runbook Step 1 |
| 00 | Sessions 16, 17, 19 and 20 not started; Letter 001 file missing | Retry the sessions; upload the letter file |

## Decisions needed

1. **Source access (structural; recommended).** Approve the 7-host allowlist request above. Without it, BIZ ATLAS cannot publish verified work.
2. **Dispatch and triage.** Approve the table above, or say which rows to change.
3. **Optional editorial calls.**
   - NYW-02 is held because its $5.0B and $6.2B figures have no source.
   - Accenture and Nike: their results are out after today's session. Cover them before or after, not both.
   - BZA-01 Oracle, still open from 12-14.
4. **Approval queue:** 6 items pending, A-20261212-001 to 004 and A-20261213-001 to 002.
5. **33RD.**
   - Runbook Step 1, then approval 33-A-004.
   - Runway video (~300 credits).
   - Regenerate the Admin API key afterwards.

## Spend

Actual USD 0.00 against estimated USD 0.00. No paid API calls today. Model estimates for today's 4 topics total about USD 2.6.

## Tomorrow

- Daily Editorial Board.
- BOJ decision on 18 Dec. The BZA BOJ pieces can follow it, once boj.or.jp is reachable.
