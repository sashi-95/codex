---
name: editorial-meeting
description: Run the Daily Editorial Board meeting end to end — intelligence, >=15 proposals per brand, independent evaluation by each board member, QA debate and EIC rebuttal, 100-point scoring, selection, briefing. Use for the daily meeting or when the founder asks the board to pick topics.
---
Chair = you (Chief of Staff). Follow docs/sop/daily-editorial-meeting.md. Never write another member's evaluation yourself.
1. `D=$(python3 tools/editorial/board.py init $(TZ=America/New_York date +%Y%m%d))`
2. Proposals (parallel subagents): `board-nyw-eic` and `board-bza-eic` in PROPOSAL MODE with the meeting dir.
3. `python3 tools/editorial/board.py check $D` — fix by re-asking the proposer, not by editing.
4. Evaluation (parallel, independent): board-research-director, board-creative-director, board-growth-director, board-localization-director, board-cfo, board-qa-director (EVALUATION MODE), board-nyw-eic (EVALUATION MODE: scores BZA), board-bza-eic (EVALUATION MODE: scores NYW). Each writes only `$D/evaluations/<id>.json`.
5. `board.py check $D` then `board.py score $D` (preliminary ranking).
6. Debate: board-qa-director DEBATE MODE on the top 12; then board-rebuttal once per brand with shortlisted topics.
7. `board.py score $D` again (QA debate verdicts apply) → `board.py decide $D --executor <session/dept>`.
8. `board.py handoff $D` creates queued parent tasks + briefs. Dispatch only if config/editorial-board.yaml auto_dispatch is true or the founder approves (/approve-topic).
9. `python3 tools/corp/corp.py validate`, commit, pull, push. Present `$D/briefing.md` to the founder.
