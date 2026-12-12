---
name: production-handoff
description: Turn selected or founder-approved board topics into approved editorial briefs and queued production tasks, then (if authorized) dispatch the production pipeline to departments.
---
1. `python3 tools/editorial/board.py handoff <meeting_dir>` → briefs in `<dir>/briefs/` and one queued parent task per topic.
2. If `auto_dispatch` is false and the topic is not founder-approved, stop and list them under founder decisions.
3. Otherwise (CEO session): /production-plan with the brief as input → child tasks across 02, 03, brand desks, 04, 16, 09-15, 20, 01 → /produce-all. Respect config/concurrency.yaml and the org container limit.
