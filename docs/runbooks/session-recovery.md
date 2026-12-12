# Runbook — session recovery

| Symptom | Action |
|---|---|
| Department did not reply to a dispatched task | `get_session` — if idle with no report, `list_events` to read why; re-send once; then mark `blocked` and escalate. |
| Session status failed / container lost | `unarchive_session` or create a replacement session with the same title and INIT_PROMPT; update `session-registry.yaml`. State survives in git. |
| Session archived by mistake | `unarchive_session <id>`; it resumes on the next message. |
| Push rejected | `git pull --no-rebase origin <shared_branch>` then push. Never force-push the shared branch. |
| Registry and reality disagree | `/agent-status`, fix the registry, note it in `audit-log.jsonl` via a task note. |
| CEO session lost | New session titled `00 — CEO / Parent Command Center` on the shared branch → `/resume-operations` → `/company-status`. |
