---
name: delegate-task
description: CEO-only. Turn an objective into a structured task for a department, record it, and dispatch it to that department's sidebar session with verified delivery. Use when the founder asks to have a department do something.
---
1. Pick the department via `config/agent-routing.yaml`. Check `config/concurrency.yaml` limits against `corp.py task list --status in_progress`.
2. Create the task: `python3 tools/corp/corp.py task new --dept NN --brand .. --lang .. --platform .. --objective ".." --priority P1 --deliverable ".." --accept ".." --est 0 --budget 0 [--dep T-..] [--input path] [--parent T-..]`.
   Any spend > 0 or publication → add `--approval ".."` and an item in `headquarters/approval-queue.yaml`; do not dispatch until approved.
3. Commit + push the task file to the shared branch.
4. Look up the session_id in `config/session-registry.yaml`. Send with `send_message` a short brief: task ID, one-line objective, "read headquarters/task-registry/tasks/<ID>.json and follow your operating loop", branch name. Never paste large context — reference artifact paths.
5. Only if `send_message` returned success: `corp.py task update <ID> --status dispatched --session <session_id> --by 00 --note "send_message delivered"`. Otherwise leave `queued` and report the failure — never claim delivery you did not verify.
