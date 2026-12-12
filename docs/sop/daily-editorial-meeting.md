# SOP — Daily Editorial Board Meeting

Workspace: sidebar session **21 — Daily Editorial Board Meeting** (falls back to 00 when the org container limit prevents 21 from starting). Skill: `/editorial-meeting`.

| ET (default) | Phase | Who | Output |
|---|---|---|---|
| 06:00 | Intelligence | NYW + BZA EIC subagents (web search) | `intelligence-NYW.md`, `intelligence-BZA.md` |
| 06:15 | Proposals (≥15/brand) | same | `proposals/NYW.json`, `proposals/BZA.json` (schema-validated) |
| 06:30 | Independent evaluation | 8 member subagents in parallel, each writes only its own file | `evaluations/<member>.json` |
| 06:30 | Debate | QA Director challenge on top 12; EIC rebuttals | `debate/qa-challenge.json`, `debate/rebuttal-*.json` |
| 06:45 | Scoring + selection | `board.py score` / `decide` (deterministic) | `scores.json`, `minutes.json`, `briefing.md`, calendar |
| 07:00 | Handoff | `board.py handoff` | briefs + queued tasks; dispatch only if authorized |
| 18:00 | Executive review | 00: `/daily-executive-brief` | `headquarters/executive-reports/` |

In practice phases 06:00–07:00 run as **one scheduled run** starting at 06:00 ET (the phases are sequential and take minutes, not 15-minute slots). The schedule is implemented as scheduled tasks (cloud triggers) firing into the board session; times are adjusted a few minutes early to avoid on-the-hour congestion. Edit times in `config/editorial-calendar.yaml` and update the scheduled tasks to match.

Independence: proposers never score their own brand; evaluators never read others' files; the chair never edits scores. Scores are aggregated by `tools/editorial/board.py`, which also enforces hard controls.

Archive: `headquarters/editorial/meetings/<YYYYMMDD>[-type]/` is permanent. Do not delete; corrections go into a new decision record.
