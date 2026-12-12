- `tasks/<TASK_ID>.json` — one file per task (schemas/task.schema.json). Managed by `tools/corp/corp.py task ...`.
- `reports/<TASK_ID>.json` — department return reports (schemas/department-report.schema.json). Submitted with `corp.py report submit`.
Status flow: queued → dispatched → in_progress → submitted → accepted (by 00) | rejected | blocked | cancelled.
