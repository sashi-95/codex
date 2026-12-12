# SOP — department session initialization

1. Charter: edit `config/departments.yaml`, run `python3 tools/corp/corp.py render`, commit, push the shared branch.
2. Create: from the CEO session, `create_session` with title `NN — Name`, prompt = `workspaces/NN-*/INIT_PROMPT.md`, source = this repo, `source_revision` and `outcome_branch` = shared branch, model from `config/model-routing.yaml`.
3. Register: write the returned `session_id` into `config/session-registry.yaml` (status `provisioned`).
4. Verify: `get_session` shows the title; the session's first reply says READY and its STATE.md has an "Initialized" line → status `initialized`, `init_ack: true`.
5. Round-trip: a real task dispatch + reply sets `message_roundtrip: true`.

Manual alternative (no session tools): open a new cloud session on this repo/branch in the app, paste `INIT_PROMPT.md`, rename to `NN — Name`, record the session URL id in the registry.
