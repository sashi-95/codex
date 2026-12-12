---
name: company-status
description: Show the AI MEDIA HOLDINGS company status board — sessions, open/blocked/done tasks per department, pending approvals, ledger totals. Use when the founder asks how the company is doing or for a status overview.
---
1. Run `python3 tools/corp/corp.py status` and `python3 tools/corp/corp.py validate`.
2. If `config/session-registry.yaml` lists sessions and you have `list_sessions`, compare status_bucket of each registered session_id and flag mismatches (archived, failed, blocked).
3. Reply with: a 3-line headline, the table, blocked items with their blocker text, pending approvals, and the one decision the founder should make next. Do not invent numbers that are not in the registry or ledger.
