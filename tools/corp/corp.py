#!/usr/bin/env python3
"""AI MEDIA HOLDINGS corporate operations CLI.

Deterministic tooling for the shared task queue, reports, registries and
workspace rendering. Every department session uses this instead of passing
transcripts around.

  python3 tools/corp/corp.py render                      # workspaces/ from config/departments.yaml
  python3 tools/corp/corp.py task new --dept 02 ...      # create a task record
  python3 tools/corp/corp.py task update T-... --status in_progress --by 02 --note "..."
  python3 tools/corp/corp.py task list [--dept 02] [--status queued]
  python3 tools/corp/corp.py task show T-...
  python3 tools/corp/corp.py report submit <report.json> # validate + mark task submitted
  python3 tools/corp/corp.py ledger add --task T-... --dept 02 --kind model --usd 0.42 --note "..."
  python3 tools/corp/corp.py status                      # company status board
  python3 tools/corp/corp.py validate                    # validate every record against schemas
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

import yaml

try:
    import jsonschema
except ImportError:  # validation degrades to required-key checks
    jsonschema = None

ROOT = Path(__file__).resolve().parents[2]
CFG = ROOT / "config"
HQ = ROOT / "headquarters"
TASKS = HQ / "task-registry" / "tasks"
REPORTS = HQ / "task-registry" / "reports"
AUDIT = HQ / "audit-log.jsonl"
LEDGER = HQ / "finance" / "ledger.csv"
APPROVALS = HQ / "approval-queue.yaml"
SCHEMAS = ROOT / "schemas"
WS = ROOT / "workspaces"


def now() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def load_yaml(p: Path):
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else None


def schema(name: str) -> dict:
    return json.loads((SCHEMAS / name).read_text())


def check(obj, schema_name: str) -> list[str]:
    s = schema(schema_name)
    if jsonschema is None:
        return [f"missing key: {k}" for k in s.get("required", []) if k not in obj]
    v = jsonschema.Draft202012Validator(s)
    return [f"{'/'.join(map(str, e.path)) or '<root>'}: {e.message}" for e in v.iter_errors(obj)]


def audit(by: str, event: str, ref: str = "") -> None:
    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    with AUDIT.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"at": now(), "by": by, "ref": ref, "event": event}, ensure_ascii=False) + "\n")


def departments() -> dict:
    return load_yaml(CFG / "departments.yaml")


def dept_index() -> dict[str, dict]:
    d = departments()
    out = {}
    for dep in d["departments"]:
        merged = {**{k: v for k, v in d["defaults"].items()}, **dep}
        out[dep["id"]] = merged
    return out


def ws_dir(dep: dict) -> Path:
    return WS / f"{dep['id']}-{dep['slug']}"


# ---------------------------------------------------------------- render
def bullet(items) -> str:
    return "\n".join(f"- {i}" for i in items)


def render_claude_md(dep: dict, idx: dict) -> str:
    rt = dep["reports_to"]
    reports_to = "Founder (Musashi)" if rt == "founder" else f"{rt} — {idx[rt]['name']}"
    scope = []
    for key in ("brand", "language", "platform"):
        if dep.get(key):
            scope.append(f"{key}: {dep[key]}")
    return f"""<!-- GENERATED from config/departments.yaml by tools/corp/corp.py render. Do not edit by hand. -->
# {dep['id']} — {dep['name']}

AI MEDIA HOLDINGS · {dep['group']}{' · ' + ', '.join(scope) if scope else ''}

**Mission:** {dep['mission']}
{chr(10) + '**Platform role (founder-set, config/platform-roles.yaml):** ' + dep['platform_role'] + chr(10) if dep.get('platform_role') else ''}
**Reports to:** {reports_to}

## Responsibilities
{bullet(dep['responsibilities'])}

## Scope boundaries
- Work only on tasks assigned to department `{dep['id']}` in `headquarters/task-registry/tasks/`.
- Write only inside `{ws_dir(dep).relative_to(ROOT)}/` plus your own task/report records and registry entries you are told to add.
{('- Out of scope: ' + dep['out_of_scope']) if dep.get('out_of_scope') else ''}

## Authorized tools and skills
- Tools: {', '.join(dep['tools'])}
- Project skills: {', '.join('/' + s for s in dep['skills'])}
- Subagents: only those in `.claude/agents/`, for bounded subtasks. Subagents cannot spawn further subagents.

## Inputs
{dep['inputs']}

## Outputs
{dep['outputs']}

## KPIs
{bullet(dep['kpis'])}

## Budget
- Paid API spend per task without approval: USD {dep['budget']['paid_api_usd_per_task']}
- Model runtime: {dep['budget']['model_runtime']}
- Log any cost you know of: `python3 tools/corp/corp.py ledger add ...`

## Requires CEO (00) / founder approval
{bullet(dep['approvals'])}

## Escalation
{dep['escalation']}

## Operating loop
1. Read `STATE.md` in this folder (your persistent memory — conversation history is not).
2. `python3 tools/corp/corp.py task list --dept {dep['id']}` and take the highest-priority `dispatched`/`queued` task whose dependencies are `accepted` or `submitted`.
3. `task update <ID> --status in_progress --by {dep['id']}`; load only the input artifacts the task references (progressive context).
4. Produce deliverables in `deliverables/<TASK_ID>/`; write the report JSON; `report submit` it.
5. Update `STATE.md` (checkpoint), commit, `git pull --no-rebase` then push to the shared branch, and reply to the CEO session with the task ID, status and report path.

Follow the Corporate Creative Constitution in `headquarters/executive-command/CONSTITUTION.md`.
"""


def render_init_prompt(dep: dict) -> str:
    d = ws_dir(dep).relative_to(ROOT)
    return f"""You are the **{dep['id']} — {dep['name']}** department of AI MEDIA HOLDINGS. This conversation is your persistent departmental workspace; the CEO / Parent Command Center (department 00) delegates work to you here.

Initialization (keep it cheap — do not start any production work):
1. Read `{d}/CLAUDE.md` (your charter) and `{d}/STATE.md`. Do not read other departments' folders or the whole repo.
2. Run `python3 tools/corp/corp.py task list --dept {dep['id']}` to confirm the task queue tool works.
3. Append an "Initialized" line with today's date and this session's purpose to `{d}/STATE.md`, commit it, `git pull --no-rebase origin <your branch>` and push.
4. Reply in 3 lines or fewer: department ID and name, mission in one sentence, and "READY".

From now on, act only on tasks recorded in `headquarters/task-registry/tasks/` for department {dep['id']}, following the operating loop in your CLAUDE.md. Never publish externally or make paid API calls without a recorded approval.
"""


def render(_args=None) -> None:
    idx = dept_index()
    manifest = []
    for dep in idx.values():
        d = ws_dir(dep)
        (d / "deliverables").mkdir(parents=True, exist_ok=True)
        (d / "deliverables" / ".gitkeep").touch()
        (d / "CLAUDE.md").write_text(render_claude_md(dep, idx), encoding="utf-8")
        (d / "INIT_PROMPT.md").write_text(render_init_prompt(dep), encoding="utf-8")
        state = d / "STATE.md"
        if not state.exists():
            state.write_text(f"# {dep['id']} — {dep['name']} · operational state\n\n"
                             "Persistent memory for this department. Update at every checkpoint.\n\n"
                             "## Current focus\n- (none)\n\n## Active tasks\n- (none)\n\n"
                             "## Decisions & learnings\n- (none)\n\n## Log\n", encoding="utf-8")
        manifest.append({"department_id": dep["id"], "title": f"{dep['id']} — {dep['name']}",
                         "workspace": str(d.relative_to(ROOT)), "group": dep["group"],
                         "init_prompt": str((d / "INIT_PROMPT.md").relative_to(ROOT))})
    out = {"generated_by": "tools/corp/corp.py render", "workspaces": manifest}
    (CFG / "workspaces.yaml").write_text("# GENERATED — edit config/departments.yaml instead\n" +
                                         yaml.safe_dump(out, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(f"rendered {len(manifest)} workspaces")


# ---------------------------------------------------------------- tasks
def task_path(tid: str) -> Path:
    return TASKS / f"{tid}.json"


def load_task(tid: str) -> dict:
    p = task_path(tid)
    if not p.exists():
        sys.exit(f"no such task: {tid}")
    return json.loads(p.read_text())


def save_task(t: dict) -> None:
    errs = check(t, "task.schema.json")
    if errs:
        sys.exit("task invalid:\n  " + "\n  ".join(errs))
    TASKS.mkdir(parents=True, exist_ok=True)
    task_path(t["task_id"]).write_text(json.dumps(t, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def next_id(parent: str | None) -> str:
    existing = {p.stem for p in TASKS.glob("T-*.json")}
    if parent:
        n = 1
        while f"{parent}.{n:02d}" in existing:
            n += 1
        return f"{parent}.{n:02d}"
    day = dt.date.today().strftime("%Y%m%d")
    n = 1
    while f"T-{day}-{n:03d}" in existing:
        n += 1
    return f"T-{day}-{n:03d}"


def task_new(a) -> None:
    if a.dept not in dept_index():
        sys.exit(f"unknown department {a.dept}")
    tid = a.id or next_id(a.parent)
    deadline = a.deadline or (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=2)).replace(microsecond=0).isoformat()
    t = {
        "task_id": tid, "parent_task_id": a.parent, "department_id": a.dept, "brand_id": a.brand,
        "language": a.lang, "platform": a.platform, "objective": a.objective, "priority": a.priority,
        "input_artifacts": a.input or [], "dependencies": a.dep or [], "expected_deliverables": a.deliverable,
        "acceptance_criteria": a.accept, "estimated_cost_usd": a.est, "authorized_budget_usd": a.budget,
        "deadline": deadline, "status": a.status, "approval_required": a.approval or [],
        "assigned_session_id": None, "blocker": None, "report_path": None,
        "created_at": now(), "updated_at": now(),
        "history": [{"at": now(), "by": a.by, "event": f"created ({a.status})"}],
    }
    save_task(t)
    audit(a.by, "task created", tid)
    print(tid)


def task_update(a) -> None:
    t = load_task(a.task_id)
    ev = []
    if a.status:
        ev.append(f"status {t['status']} -> {a.status}")
        t["status"] = a.status
    if a.session:
        t["assigned_session_id"] = a.session
        ev.append(f"assigned {a.session}")
    if a.blocker is not None:
        t["blocker"] = a.blocker or None
        ev.append(f"blocker: {a.blocker or 'cleared'}")
    if a.note:
        ev.append(a.note)
    t["updated_at"] = now()
    t["history"].append({"at": now(), "by": a.by, "event": "; ".join(ev) or "touched"})
    save_task(t)
    audit(a.by, "; ".join(ev), a.task_id)
    print(f"{a.task_id}: {t['status']}")


def all_tasks() -> list[dict]:
    return [json.loads(p.read_text()) for p in sorted(TASKS.glob("T-*.json"))]


def task_list(a) -> None:
    rows = [t for t in all_tasks() if (not a.dept or t["department_id"] == a.dept)
            and (not a.status or t["status"] == a.status) and (not a.parent or t.get("parent_task_id") == a.parent)]
    if not rows:
        print("(no tasks)")
    for t in rows:
        deps = ",".join(t["dependencies"]) or "-"
        print(f"{t['task_id']:<18} {t['department_id']} {t['priority']} {t['status']:<11} deps={deps}  {t['objective'][:70]}")


def task_show(a) -> None:
    print(json.dumps(load_task(a.task_id), indent=2, ensure_ascii=False))


# ---------------------------------------------------------------- reports
def report_submit(a) -> None:
    p = Path(a.path)
    r = json.loads(p.read_text())
    errs = check(r, "department-report.schema.json")
    if errs:
        sys.exit("report invalid:\n  " + "\n  ".join(errs))
    REPORTS.mkdir(parents=True, exist_ok=True)
    dest = REPORTS / f"{r['task_id']}.json"
    if p.resolve() != dest.resolve():
        dest.write_text(json.dumps(r, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    t = load_task(r["task_id"])
    t["status"] = "submitted" if r["status"] == "submitted" else "blocked" if r["status"] == "blocked" else "in_progress"
    t["report_path"] = str(dest.relative_to(ROOT))
    t["updated_at"] = now()
    t["history"].append({"at": now(), "by": r["department_id"], "event": f"report {r['status']}"})
    save_task(t)
    audit(r["department_id"], f"report {r['status']}", r["task_id"])
    print(f"{r['task_id']}: report accepted into registry, task -> {t['status']}")


# ---------------------------------------------------------------- ledger
def ledger_add(a) -> None:
    new = not LEDGER.exists()
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with LEDGER.open("a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["at", "task_id", "department_id", "kind", "estimate_or_actual", "usd", "note"])
        w.writerow([now(), a.task, a.dept, a.kind, a.type, f"{a.usd:.4f}", a.note or ""])
    audit(a.dept, f"ledger {a.type} {a.kind} {a.usd}", a.task)
    print("logged")


# ---------------------------------------------------------------- status / validate
def status(_a) -> None:
    idx = dept_index()
    tasks = all_tasks()
    reg = load_yaml(CFG / "session-registry.yaml") or {"sessions": []}
    sess = {s["department_id"]: s for s in reg.get("sessions", [])}
    print(f"AI MEDIA HOLDINGS — status at {now()}")
    print(f"{'dept':<5}{'name':<34}{'session':<30}{'open':>5}{'blocked':>8}{'done':>6}")
    for i, dep in idx.items():
        ts = [t for t in tasks if t["department_id"] == i]
        open_ = sum(t["status"] in ("queued", "dispatched", "in_progress") for t in ts)
        blk = sum(t["status"] == "blocked" for t in ts)
        done = sum(t["status"] in ("submitted", "accepted") for t in ts)
        s = sess.get(i, {})
        print(f"{i:<5}{dep['name'][:33]:<34}{(s.get('session_id') or s.get('status') or '-')[:29]:<30}{open_:>5}{blk:>8}{done:>6}")
    appr = load_yaml(APPROVALS) or {}
    pend = [x for x in appr.get("items", []) or [] if x.get("status") == "pending"]
    print(f"\npending approvals: {len(pend)}")
    if LEDGER.exists():
        rows = list(csv.DictReader(LEDGER.open(encoding="utf-8")))
        act = sum(float(r["usd"]) for r in rows if r["estimate_or_actual"] == "actual")
        est = sum(float(r["usd"]) for r in rows if r["estimate_or_actual"] == "estimate")
        print(f"ledger: actual USD {act:.2f} · estimated USD {est:.2f}")


def validate(_a) -> None:
    bad = 0
    for p in sorted(CFG.glob("*.yaml")) + sorted((HQ).rglob("*.yaml")):
        try:
            load_yaml(p)
        except yaml.YAMLError as e:
            bad += 1
            print(f"YAML  {p.relative_to(ROOT)}: {e}")
    for p in sorted(TASKS.glob("*.json")):
        for e in check(json.loads(p.read_text()), "task.schema.json"):
            bad += 1
            print(f"TASK  {p.name}: {e}")
    for p in sorted(REPORTS.glob("*.json")):
        for e in check(json.loads(p.read_text()), "department-report.schema.json"):
            bad += 1
            print(f"REPORT {p.name}: {e}")
    reg = load_yaml(CFG / "session-registry.yaml")
    if reg:
        for e in check(reg, "session-registry.schema.json"):
            bad += 1
            print(f"SESSION-REGISTRY: {e}")
    ids = set(dept_index())
    for t in all_tasks():
        for dep in t["dependencies"]:
            if not task_path(dep).exists():
                bad += 1
                print(f"TASK  {t['task_id']}: unknown dependency {dep}")
        if t["department_id"] not in ids:
            bad += 1
    print("OK" if not bad else f"{bad} problem(s)")
    sys.exit(1 if bad else 0)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("render").set_defaults(fn=render)
    sub.add_parser("status").set_defaults(fn=status)
    sub.add_parser("validate").set_defaults(fn=validate)

    tp = sub.add_parser("task").add_subparsers(dest="tcmd", required=True)
    n = tp.add_parser("new")
    n.add_argument("--id")
    n.add_argument("--parent")
    n.add_argument("--dept", required=True)
    n.add_argument("--brand", default="HQ", choices=["NYW", "BZA", "HQ"])
    n.add_argument("--lang", default="n/a")
    n.add_argument("--platform", default="internal")
    n.add_argument("--objective", required=True)
    n.add_argument("--priority", default="P2")
    n.add_argument("--input", action="append")
    n.add_argument("--dep", action="append")
    n.add_argument("--deliverable", action="append", required=True)
    n.add_argument("--accept", action="append", required=True)
    n.add_argument("--est", type=float, default=0.0)
    n.add_argument("--budget", type=float, default=0.0)
    n.add_argument("--deadline")
    n.add_argument("--status", default="queued")
    n.add_argument("--approval", action="append")
    n.add_argument("--by", default="00")
    n.set_defaults(fn=task_new)
    u = tp.add_parser("update")
    u.add_argument("task_id")
    u.add_argument("--status")
    u.add_argument("--session")
    u.add_argument("--blocker")
    u.add_argument("--note")
    u.add_argument("--by", required=True)
    u.set_defaults(fn=task_update)
    ls = tp.add_parser("list")
    ls.add_argument("--dept")
    ls.add_argument("--status")
    ls.add_argument("--parent")
    ls.set_defaults(fn=task_list)
    sh = tp.add_parser("show")
    sh.add_argument("task_id")
    sh.set_defaults(fn=task_show)

    rp = sub.add_parser("report").add_subparsers(dest="rcmd", required=True)
    rs = rp.add_parser("submit")
    rs.add_argument("path")
    rs.set_defaults(fn=report_submit)

    lp = sub.add_parser("ledger").add_subparsers(dest="lcmd", required=True)
    la = lp.add_parser("add")
    la.add_argument("--task", required=True)
    la.add_argument("--dept", required=True)
    la.add_argument("--kind", required=True, help="model | paid-api | tooling | other")
    la.add_argument("--type", default="actual", choices=["actual", "estimate"])
    la.add_argument("--usd", type=float, required=True)
    la.add_argument("--note")
    la.set_defaults(fn=ledger_add)

    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
