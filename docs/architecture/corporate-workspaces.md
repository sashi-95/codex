# Corporate workspaces — architecture

## Goal
The Claude Code sidebar is the org chart: one named, resumable conversation per department, with **00 — CEO / Parent Command Center** as the parent.

## Five kinds of "agent" (and which we use)
| Kind | What it is here | Visible in sidebar | Used for |
|---|---|---|---|
| 1. Visible independent session | Cloud Claude Code session created by the CEO session (`create_session`), titled `NN — Name` | **Yes** | Each department's workspace |
| 2. Agent Team teammate | Experimental Agent Teams feature | — | **Not enabled in this environment; not used** |
| 3. Background subagent | `.claude/agents/*.md` via the Agent tool inside a session; spawn depth limit 1 | No (inside a session) | Bounded subtasks |
| 4. SDK worker | Claude Agent SDK process | No | **Deferred** (needs API key + host; owner 19) |
| 5. Logical department | `config/departments.yaml` + `workspaces/NN-*/` charter + `STATE.md` | n/a | Persistent identity, independent of any running model |

Department identity (5) is separate from execution (1/3). A session can be archived and a new one created for the same department; it resumes from `STATE.md` and the task registry, not from chat history.

## Layout
```
config/            departments (truth), workspaces (generated), session-registry, routing, concurrency, models
schemas/           task, department-report, session-registry
headquarters/      executive-command/ task-registry/{tasks,reports} registries/ finance/ executive-reports/
                   approval-queue.yaml audit-log.jsonl
workspaces/NN-*/   CLAUDE.md (charter, generated) STATE.md (memory) INIT_PROMPT.md deliverables/<TASK_ID>/
tools/corp/corp.py deterministic task/report/ledger/registry tool
.claude/skills/    12 executive skills   .claude/agents/  3 bounded subagents
```

## Progressive context loading
Root `CLAUDE.md` is short. A department reads only its own charter + `STATE.md`, then only the artifacts its task references. No department receives the whole corporate knowledge base.

## Lifecycle
initialize (INIT_PROMPT) → idle (no model use) → activate (task message) → execute → checkpoint (STATE.md + commit) → submit report → idle. Suspension = idle; resumption = `/resume-operations`; failure → `docs/runbooks/session-recovery.md`; escalation → task `blocked` + message to 00.
