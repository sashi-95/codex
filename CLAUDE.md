# AI MEDIA HOLDINGS — repository guide

This repo is the operating system of an AI-native media company (brands: NY WATCH, BIZ ATLAS; JA/EN).
It also still contains the earlier Next.js dashboard portal (`src/`, `package.json`) — leave it working.

## Where things are
- `config/departments.yaml` — departments 00–23 (source of truth). `python3 tools/corp/corp.py render` regenerates `workspaces/*/CLAUDE.md` + `INIT_PROMPT.md`.
- `config/session-registry.yaml` — which sidebar session belongs to which department.
- `workspaces/NN-slug/` — each department's charter (`CLAUDE.md`), persistent memory (`STATE.md`), deliverables.
- `headquarters/` — task queue, reports, registries, approval queue, ledger, audit log, executive reports.
- `schemas/` — JSON Schemas for tasks, department reports, session registry.
- `config/platform-roles.yaml` — one job per platform (X 思考と仮説, YouTube 実験と作品, Instagram 美学と世界観, TikTok 新規層への認知, LinkedIn 信用とビジネス機会, Zendesk Community 専門性の実証).
- `config/editorial-board.yaml`, `topic-scoring.yaml`, `editorial-calendar.yaml`, `production-targets.yaml` — Daily Editorial Board (dept 21); engine `tools/editorial/board.py`; archive `headquarters/editorial/meetings/`.
- `docs/architecture/`, `docs/sop/`, `docs/runbooks/` — how the multi-session company works.

## Rules for every session
- Identify your department from your first message / session title, then read **only** `workspaces/<your dept>/CLAUDE.md` and `STATE.md`. Load other files only when a task references them.
- All task state goes through `python3 tools/corp/corp.py` (never hand-edit task JSON). Run `corp.py validate` before committing.
- Never publish externally, post to any platform, or make paid API calls without an approved item in `headquarters/approval-queue.yaml`.
- Follow `headquarters/executive-command/CONSTITUTION.md`. No claim without a source in the claim ledger.
- Commit small, then `git pull --no-rebase` and push to the shared operations branch named in `config/session-registry.yaml`.
- Editorial decisions follow `docs/governance/editorial-decision-policy.md`. AI proposes, debates and produces; the founder governs.
