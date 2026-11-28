"""CLI: python -m creative_engine.cli run <brief.json> --out <dir> [--job-id X]"""
from __future__ import annotations

import argparse
import json
import sys
import time
import zipfile
from pathlib import Path

from .brief import Brief
from .compliance import lint_script
from .ledger import append, job_cost_rows
from .providers import get_provider
from .qa import check_render
from .render import render_script


def run(brief_path: str, out: str, job_id: str, ledger: str | None, founder_minutes: float) -> dict:
    t0 = time.time()
    brief = Brief.load(brief_path)
    sp, vp = get_provider("script"), get_provider("video")
    from .scripts import generate_scripts
    scripts = generate_scripts(brief, sp)
    outdir = Path(out) / job_id
    outdir.mkdir(parents=True, exist_ok=True)
    results = []
    for s in scripts:
        issues = lint_script(s, brief)
        r = render_script(brief, s, outdir)
        vp.record_render(r["target_duration"])
        qa = check_render(r, issues)
        results.append({"script": s.to_dict(), "render": {k: r[k] for k in ("video", "frames")}, "qa": qa})
    report = {"job_id": job_id, "brand": brief.brand, "spec_work": brief.is_spec_work,
              "elapsed_s": round(time.time() - t0, 1),
              "all_passed": all(x["qa"]["passed"] for x in results),
              "est_api_cost_usd": round(sum(u.est_cost_usd for u in sp.usage + vp.usage), 2),
              "deliverables": results,
              "delivery_status": "HELD - requires founder approval before sending to customer"}
    (outdir / "qa_report.json").write_text(json.dumps(report, indent=2))
    (outdir / "scripts.md").write_text(_scripts_md(brief, scripts))
    with zipfile.ZipFile(outdir / f"{job_id}_delivery_package.zip", "w") as z:
        for x in results:
            z.write(x["render"]["video"], Path(x["render"]["video"]).name)
        z.write(outdir / "scripts.md", "scripts.md")
    if ledger:
        append(Path(ledger), job_cost_rows(job_id, sp.usage + vp.usage, founder_minutes))
    return report


def _scripts_md(brief: Brief, scripts) -> str:
    lines = [f"# {brief.brand} — Creative Hypotheses\n"]
    for s in scripts:
        lines += [f"## {s.hypothesis_id}: {s.angle} ({s.duration}s)", f"**Hypothesis:** {s.hypothesis}\n",
                  "| # | Role | On-screen | Voiceover / caption | Sec |", "|---|---|---|---|---|"]
        lines += [f"| {i+1} | {sc.role} | {sc.on_screen} | {sc.voiceover} | {sc.seconds} |"
                  for i, sc in enumerate(s.scenes)]
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="creative_engine")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("brief")
    r.add_argument("--out", default="output")
    r.add_argument("--job-id", default=None)
    r.add_argument("--ledger", default=None)
    r.add_argument("--founder-minutes", type=float, default=0)
    a = ap.parse_args(argv)
    job = a.job_id or Path(a.brief).stem
    rep = run(a.brief, a.out, job, a.ledger, a.founder_minutes)
    for d in rep["deliverables"]:
        q = d["qa"]
        print(f"{d['script']['hypothesis_id']} {'PASS' if q['passed'] else 'FAIL'} {q['duration_s']}s {q['video']}")
        for k, v in q["checks"].items():
            if not v:
                print(f"   failed: {k}")
        for i in q["lint_issues"]:
            print(f"   lint: {i}")
    print(f"job={rep['job_id']} all_passed={rep['all_passed']} elapsed={rep['elapsed_s']}s "
          f"est_api_cost=${rep['est_api_cost_usd']} delivery={rep['delivery_status']}")
    return 0 if rep["all_passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
