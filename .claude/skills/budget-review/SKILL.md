---
name: budget-review
description: Review spend from headquarters/finance/ledger.csv against task budgets — actual vs estimate per department and per task, overruns, unlogged tasks.
---
1. Load the ledger and all tasks. Sum actual and estimate by department and task; compare with `authorized_budget_usd`.
2. Flag: actual > authorized, submitted tasks with no ledger entry, any paid-api entry without an approved approval item.
3. Output a table and 3 recommendations. Write it to `headquarters/executive-reports/<date>-budget-review.md` when asked for a saved review.
