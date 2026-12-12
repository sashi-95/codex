---
name: resume-operations
description: Resume work after a pause, restart or new session — rebuild context from persistent state, not chat history. Use at the start of any department or CEO session that is picking work back up.
---
1. `git pull --no-rebase` on the shared branch named in `config/session-registry.yaml`.
2. Read your department's `STATE.md`; run `corp.py task list --dept <ID>`.
3. Tasks `in_progress` with no recent history: check deliverables on disk, then continue or mark blocked.
4. CEO only: additionally run /company-status and re-check dispatched tasks that never got a reply (see docs/runbooks/session-recovery.md).
5. Reply with what you resumed and the next action.
