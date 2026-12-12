---
name: reject-topic
description: Founder rejection or override of a board topic — records it in the minutes, cancels any queued handoff task, updates the calendar. Only on the founder's explicit words.
---
Arguments: topic_id and reason. `python3 tools/editorial/board.py decision <dir> <topic_id> founder-rejected --reason "..."`; if the decision has a handoff_task_id, `corp.py task update <id> --status cancelled --by 00 --note "founder rejected"`; set the calendar entry status to rejected. Record the reason so future meetings learn from it.
