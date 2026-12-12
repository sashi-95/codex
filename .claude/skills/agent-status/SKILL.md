---
name: agent-status
description: Show which executors exist and their state — registered sidebar sessions (live status via list_sessions/get_session where available), project subagents in .claude/agents, and deferred executors.
---
1. Read `config/session-registry.yaml`; if session tools exist, call `get_session` / `list_sessions` and report status_bucket per department, flagging failed/archived/blocked.
2. List `.claude/agents/*.md` names and descriptions.
3. Note executors marked deferred/unavailable in `config/agent-routing.yaml`.
