---
name: produce-all
description: CEO-only. Execute a production plan wave by wave — dispatch every task whose dependencies are done, wait for department reports, accept or reject, continue until the final QA review. Argument is the parent task ID.
---
1. `corp.py task list --parent <PARENT>`; a task is ready when status is draft/queued and every dependency is submitted/accepted.
2. Dispatch all ready tasks (respect `config/concurrency.yaml`) using the /delegate-task procedure; promote draft→queued first.
3. End the turn and wait — department replies arrive as new messages. Do not poll or sleep.
4. On each reply: `git pull --no-rebase`, read the report, check acceptance criteria, then `task update --status accepted` or `rejected` with a note (one re-dispatch max, then blocked + escalate).
5. When the final 03 review is accepted, write the consolidated report to `headquarters/executive-reports/` and present it. Nothing is published.
