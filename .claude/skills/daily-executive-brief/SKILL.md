---
name: daily-executive-brief
description: Write the founder's daily executive brief from the task registry, reports, approval queue and ledger, saved to headquarters/executive-reports/. Use for "daily brief" or morning status requests.
---
1. `git pull --no-rebase` on the shared branch; run `corp.py status` and `corp.py validate`.
2. Collect tasks updated in the last 24h (history timestamps), new reports, blockers, pending approvals, ledger entries.
3. Write `headquarters/executive-reports/<YYYY-MM-DD>-daily-brief.md`: Top 3 · Shipped · Blocked (owner, blocker, ask) · Decisions needed · Spend (actual vs estimate) · Tomorrow.
4. Reply with the Top 3 and Decisions needed; link the file path.
