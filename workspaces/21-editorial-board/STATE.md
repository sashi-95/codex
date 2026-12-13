# 21 — Daily Editorial Board Meeting · operational state

Persistent memory for this department. Update at every checkpoint.

## Current focus
- (none)

## Active tasks
- (none)

## Decisions & learnings
- (none)

## Log
- 2026-12-12T04:17Z Initialized as 21 — Daily Editorial Board Meeting chair. No tasks, no meetings archived yet. Awaiting /editorial-meeting or scheduled message.
- 2026-12-12 Meeting 20261212: proposals, 8 evaluations, QA debate, rebuttals and score complete. BLOCKED at 'board.py decide': KeyError 'long_form_max' (board.py:191 reads protocol.long_form_max; config/editorial-board.yaml defines long_form_selection_max). Escalated to CEO; not patching tools/config (out of scope).
- 2026-12-12 Meeting 20261212 COMPLETE (decide/handoff run by 00 after board.py fix). Selected NYW-01, BZA-11, BZA-03, BZA-13 -> queued T-20261212-002..005, not dispatched (awaiting founder). Founder decisions pending: BZA-01, NYW-08, NYW-13, BZA-06. Do NOT rerun 20261212 (would overwrite archive); resume scheduled meetings 2026-12-13.
- 2026-12-13 Meeting 20261213 COMPLETE (executor 21). Selected BZA-03 (T-20261213-001), BZA-06 (T-20261213-002); queued, NOT dispatched (auto_dispatch=false). Escalated for founder: BZA-01 (top score 79.5), NYW-01, NYW-12, NYW-14, BZA-02, BZA-13 etc. Notes: all source URLs unverified; QA fixes required (BZA-01 drop $50B lease guarantee; BZA-03 BOJ not Reuters Tankan).
