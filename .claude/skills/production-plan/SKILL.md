---
name: production-plan
description: CEO-only. Build a dependency-ordered production plan (task tree) for a topic across departments using the standard pipeline, without dispatching. Arguments are brand and topic.
---
1. Read `config/agent-routing.yaml` `standard_pipeline` and routes; choose brand desks (NYW → 05/06, BZA → 07/08).
2. Create a parent task for 00, then child tasks per stage with `--parent` and `--dep` linking each to the stage before it (`corp.py task new ... --status draft`).
3. Every child: concrete deliverable paths under the department's `deliverables/<TASK_ID>/`, acceptance criteria, est/budget (0 unless approved), approval flags for anything external.
4. Write the plan summary to `headquarters/executive-reports/<date>-plan-<slug>.md` and show the founder the tree. Dispatch only with /produce-all or /delegate-task.
