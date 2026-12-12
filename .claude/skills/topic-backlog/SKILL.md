---
name: topic-backlog
description: Show the editorial topic backlog — topics scored >= threshold but not selected, with age, score, brand, category and whether still timely.
---
Collect decisions with decision `backlog` or `shortlisted-not-selected` from all `headquarters/editorial/meetings/*/minutes.json`, join titles from scores.json, sort by score, mark current_news older than 3 days as likely stale, and present the top 20.
