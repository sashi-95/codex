---
name: department-status
description: Report one department's state — its STATE.md focus, tasks, latest report. Argument is the department ID (e.g. 02). Use when asked about a specific department.
---
1. Department ID = the argument, or your own department if you are a department session.
2. Read `workspaces/<ID>-*/STATE.md`; run `python3 tools/corp/corp.py task list --dept <ID>`.
3. For the newest submitted task, read its report in `headquarters/task-registry/reports/`.
4. Reply: current focus, tasks by status, last deliverable paths, open issues, next action.
