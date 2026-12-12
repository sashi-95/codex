---
name: breaking-news-meeting
description: Run a fast editorial board meeting for a breaking development — 3-5 proposals for the affected brand, QA + CFO + Growth evaluation only, decide within the same turn. Argument is the event description.
---
1. `D=$(python3 tools/editorial/board.py init <YYYYMMDD> --type breaking)`.
2. The relevant brand EIC subagent writes `proposals/<BRAND>.json` with 3-5 current_news proposals about the event (primary sources required).
3. Evaluate with board-qa-director, board-growth-director, board-cfo and board-research-director (independent files).
4. `board.py score`, `board.py decide --executor ...`; sensitive or disputed facts → escalate to founder, never rush past QA.
5. Hand off only with founder approval; brief the founder in 5 lines.
