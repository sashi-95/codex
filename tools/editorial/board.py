#!/usr/bin/env python3
"""Daily Editorial Board — deterministic meeting engine.

  board.py init   <YYYYMMDD> [--type daily|breaking|weekly]   create meeting dir
  board.py check  <meeting_dir>                               validate proposals + evaluations
  board.py score  <meeting_dir>                               aggregate scores, apply hard controls -> scores.json
  board.py decide <meeting_dir> [--select ID ...] [--executor X] minutes.json + briefing.md + calendar
  board.py handoff <meeting_dir> [--parent-dept 21]           registry tasks for selected topics (status queued)
  board.py decision <meeting_dir> <topic_id> founder-approved|founder-rejected --reason "..."

Scores from config/topic-scoring.yaml; governance from config/editorial-board.yaml.
The engine never changes a member's score; debate outcomes enter only through QA verdicts and flags.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

import yaml

try:
    import jsonschema
except ImportError:
    jsonschema = None

ROOT = Path(__file__).resolve().parents[2]
MEET = ROOT / "headquarters" / "editorial" / "meetings"
CFG = ROOT / "config"


def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def y(p):
    return yaml.safe_load((CFG / p).read_text())


def errs(obj, schema):
    if jsonschema is None:
        return []
    s = json.loads((ROOT / "schemas" / schema).read_text())
    return [f"{'/'.join(map(str, e.path))}: {e.message}" for e in jsonschema.Draft202012Validator(s).iter_errors(obj)]


def load_json(p: Path, default=None):
    return json.loads(p.read_text()) if p.exists() else default


def proposals(d: Path) -> list[dict]:
    out = []
    for f in sorted((d / "proposals").glob("*.json")):
        out += load_json(f, [])
    return out


def evaluations(d: Path) -> dict[str, list[dict]]:
    return {f.stem: load_json(f, {}).get("evaluations", []) for f in sorted((d / "evaluations").glob("*.json"))}


# ------------------------------------------------------------------ init
def init(a):
    d = MEET / (a.date + ("" if a.type == "daily" else f"-{a.type}"))
    for sub in ("proposals", "evaluations", "debate"):
        (d / sub).mkdir(parents=True, exist_ok=True)
    (d / "meta.json").write_text(json.dumps({"date": a.date, "type": a.type, "created_at": now()}, indent=2))
    print(d.relative_to(ROOT))


# ------------------------------------------------------------------ check
def check(a):
    d = ROOT / a.dir
    ps = proposals(d)
    bad = 0
    ids = set()
    for p in ps:
        for e in errs(p, "topic-proposal.schema.json"):
            bad += 1
            print(f"PROPOSAL {p.get('topic_id')}: {e}")
        if p.get("topic_id") in ids:
            bad += 1
            print(f"PROPOSAL duplicate id {p['topic_id']}")
        ids.add(p.get("topic_id"))
    by = {b: sum(p.get("brand") == b for p in ps) for b in ("NYW", "BZA")}
    need = y("editorial-board.yaml")["protocol"]["proposals_per_brand_min"]
    for b, n in by.items():
        if n < need:
            print(f"WARN {b}: {n} proposals (< {need})")
    dims = y("topic-scoring.yaml")["dimensions"]
    for m, evs in evaluations(d).items():
        for ev in evs:
            if ev.get("topic_id") not in ids:
                bad += 1
                print(f"EVAL {m}: unknown topic {ev.get('topic_id')}")
            for k, v in (ev.get("scores") or {}).items():
                if k not in dims or not (0 <= float(v) <= dims[k]["max"]):
                    bad += 1
                    print(f"EVAL {m} {ev.get('topic_id')}: bad score {k}={v}")
    print(f"proposals {by}, evaluators {sorted(evaluations(d))}: " + ("OK" if not bad else f"{bad} problem(s)"))
    return bad


# ------------------------------------------------------------------ score
def score(a):
    d = ROOT / a.dir
    if check(a):
        sys.exit("fix validation problems first")
    sc = y("topic-scoring.yaml")
    gov = y("editorial-board.yaml")["governance"]
    dims = sc["dimensions"]
    evs = evaluations(d)
    qa_debate = {x["topic_id"]: x for x in load_json(d / "debate" / "qa-challenge.json", [])}
    rows = []
    for p in proposals(d):
        tid = p["topic_id"]
        scores, conf, flags, verdicts, comments = {}, {}, set(), {}, {}
        for member, lst in evs.items():
            for ev in lst:
                if ev["topic_id"] != tid:
                    continue
                for k, v in (ev.get("scores") or {}).items():
                    scores.setdefault(k, []).append(float(v))
                for k, c in (ev.get("confidence") or {}).items():
                    if c == "low":
                        conf[k] = "low"
                flags |= set(ev.get("flags") or [])
                if ev.get("verdict"):
                    verdicts[member] = ev["verdict"]
                comments[member] = ev.get("comment", "")
        if tid in qa_debate:
            verdicts["qa-director(debate)"] = qa_debate[tid].get("verdict", "pass")
        final = {k: round(sum(v) / len(v), 1) for k, v in scores.items()}
        missing = [k for k in dims if k not in final]
        total = round(sum(final.values()), 1)
        hits = []
        if "veto" in verdicts.get("qa-director", "") or "veto" in verdicts.get("qa-director(debate)", ""):
            hits.append("QA veto")
        if any(v == "veto" for m, v in verdicts.items() if not m.startswith("qa-director")):
            hits.append("member veto (" + ",".join(m for m, v in verdicts.items() if v == "veto" and not m.startswith("qa")) + ")")
        if {"legal", "copyright"} & flags:
            hits.append("legal/copyright flag")
        if p["est_cost_usd"].get("paid_generation", 0) > gov["spend_limit_usd_per_day"]:
            hits.append("paid spend above daily limit")
        if p.get("sensitive") or "sensitive" in flags:
            hits.append("sensitive topic")
        rows.append({"topic_id": tid, "brand": p["brand"], "category": p["category"], "title": p["working_title"],
                     "total_score": total, "scores": final, "missing_dimensions": missing,
                     "low_confidence": sorted(conf), "flags": sorted(flags), "verdicts": verdicts,
                     "hard_control_hits": hits, "comments": comments,
                     "est_cost_usd": p["est_cost_usd"]})
    rows.sort(key=lambda r: (-r["total_score"], r["topic_id"]))
    for i, r in enumerate(rows, 1):
        r["rank"] = i
    (d / "scores.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False))
    print(f"{'#':>3} {'topic':<16}{'cat':<16}{'score':>6}  hits")
    for r in rows[:40]:
        print(f"{r['rank']:>3} {r['topic_id']:<16}{r['category']:<16}{r['total_score']:>6}  {'; '.join(r['hard_control_hits'])}")


# ------------------------------------------------------------------ decide
def auto_select(rows, cap, minimum, mix):
    """Highest score first, hard-control-free, >= minimum; then prefer categories under their target share."""
    eligible = [r for r in rows if not r["hard_control_hits"] and r["total_score"] >= minimum]
    chosen = []
    for r in eligible:
        if len(chosen) >= cap:
            break
        cnt = sum(c["category"] == r["category"] for c in chosen)
        if cnt + 1 > max(1, round(mix.get(r["category"], 0.1) * cap)) and len(eligible) > cap:
            continue
        chosen.append(r)
    for r in eligible:  # fill remaining slots if mix rule left gaps
        if len(chosen) >= cap:
            break
        if r not in chosen:
            chosen.append(r)
    return chosen


def decide(a):
    d = ROOT / a.dir
    rows = load_json(d / "scores.json")
    if rows is None:
        sys.exit("run score first")
    eb = y("editorial-board.yaml")
    tg = y("production-targets.yaml")
    cap = eb["protocol"]["long_form_selection_max"]
    minimum = eb["protocol"]["min_score_to_select"]
    chosen = [r for r in rows if r["topic_id"] in set(a.select)] if a.select else auto_select(rows, cap, minimum, tg["portfolio_targets"])
    chosen_ids = {r["topic_id"] for r in chosen}
    short = rows[: eb["protocol"]["shortlist_size"]]
    short_ids = {r["topic_id"] for r in short}
    rebut = {}
    for f in (d / "debate").glob("rebuttal-*.json"):
        for x in load_json(f, []):
            rebut[x["topic_id"]] = x
    qa = {x["topic_id"]: x for x in load_json(d / "debate" / "qa-challenge.json", [])}
    decisions, disagreements, attention = [], [], []
    for r in rows:
        tid = r["topic_id"]
        if r["hard_control_hits"]:
            dec = "escalated" if any(h in ("sensitive topic", "paid spend above daily limit", "legal/copyright flag") for h in r["hard_control_hits"]) and "QA veto" not in r["hard_control_hits"] else "rejected"
        elif tid in chosen_ids:
            dec = "selected"
        elif tid in short_ids:
            dec = "shortlisted-not-selected"
        elif r["total_score"] >= minimum:
            dec = "backlog"
        else:
            dec = "rejected"
        reasons = []
        if dec == "selected":
            reasons.append(f"score {r['total_score']} (rank {r['rank']}), no hard-control hits, category {r['category']}")
        if r["hard_control_hits"]:
            reasons.append("hard controls: " + "; ".join(r["hard_control_hits"]))
        if dec in ("rejected",) and not r["hard_control_hits"]:
            reasons.append(f"score {r['total_score']} below {minimum}")
        if dec in ("shortlisted-not-selected", "backlog"):
            reasons.append(f"score {r['total_score']}; capacity {cap} long-form/day or portfolio balance")
        weakest = r["comments"].get("qa-director")
        if weakest:
            reasons.append("QA: " + weakest[:200])
        dis = []
        sv = set(r["verdicts"].values())
        if "pass" in sv and ({"concern", "veto"} & sv):
            dis.append(f"{tid}: verdicts split " + ", ".join(f"{m}={v}" for m, v in r["verdicts"].items()))
        rb = rebut.get(tid)
        if rb and rb.get("response") == "contest" and rb.get("remaining_disagreement"):
            dis.append(f"{tid}: EIC contests QA — {rb['remaining_disagreement']}")
        disagreements += dis
        if dec == "escalated":
            attention.append(f"{tid} '{r['title']}': {'; '.join(r['hard_control_hits'])}")
        decisions.append({"topic_id": tid, "decision": dec, "total_score": r["total_score"], "scores": r["scores"],
                          "low_confidence": r["low_confidence"], "hard_control_hits": r["hard_control_hits"],
                          "reasons": reasons or ["—"], "disagreements": dis, "handoff_task_id": None,
                          "decided_by": "board", "decided_at": now()})
    for dd in decisions:
        for e in errs(dd, "editorial-decision.schema.json"):
            sys.exit(f"decision invalid {dd['topic_id']}: {e}")
    meta = load_json(d / "meta.json", {})
    intel = "\n".join((d / f).read_text()[:1500] for f in ("intelligence-NYW.md", "intelligence-BZA.md") if (d / f).exists())
    mix = {}
    for r in chosen:
        mix[r["category"]] = mix.get(r["category"], 0) + 1
    minutes = {
        "meeting_id": "EB-" + d.name, "type": meta.get("type", "daily"), "date": meta.get("date", d.name[:8]),
        "executor": a.executor, "attendees": [m["title"] for m in eb["board"]["members"]],
        "intelligence_summary": intel or "(none recorded)",
        "proposal_count": {b: sum(r["brand"] == b for r in rows) for b in ("NYW", "BZA")},
        "ranked": [{"rank": r["rank"], "topic_id": r["topic_id"], "total_score": r["total_score"], "title": r["title"]} for r in rows],
        "decisions": decisions, "disagreements": disagreements,
        "risks": sorted({f"{r['topic_id']}: {', '.join(r['flags'])}" for r in rows if r["flags"] and r["topic_id"] in short_ids}),
        "founder_attention": attention + [f"Approve production of {len(chosen)} selected topic(s); auto_dispatch is {eb['governance']['auto_dispatch']}"],
        "data_gaps": ["No platform analytics connected (YouTube/X/TikTok/Instagram): audience_demand is inferred from web signals, not measured",
                      "No search-volume API: search demand not quantified"] + [f"{r['topic_id']}: low confidence on {', '.join(r['low_confidence'])}" for r in rows if r["low_confidence"] and r["topic_id"] in short_ids],
        "portfolio_mix": mix,
    }
    e = errs(minutes, "meeting-minutes.schema.json")
    if e:
        sys.exit("minutes invalid: " + "; ".join(e))
    (d / "minutes.json").write_text(json.dumps(minutes, indent=2, ensure_ascii=False))
    write_briefing(d, minutes, rows, chosen, short, qa, rebut)
    cal = y("editorial-calendar.yaml")
    cal["entries"] = [x for x in cal.get("entries") or [] if x.get("meeting_id") != minutes["meeting_id"]]
    for r in chosen:
        cal["entries"].append({"meeting_id": minutes["meeting_id"], "topic_id": r["topic_id"], "brand": r["brand"], "title": r["title"],
                               "category": r["category"], "status": "selected-awaiting-founder" if not eb["governance"]["auto_dispatch"] else "selected",
                               "target_date": (dt.date.today() + dt.timedelta(days=3)).isoformat()})
    (CFG / "editorial-calendar.yaml").write_text(yaml.safe_dump(cal, sort_keys=False, allow_unicode=True))
    print(f"minutes + briefing written; selected: {', '.join(chosen_ids) or 'none'}")


def write_briefing(d, m, rows, chosen, short, qa, rebut):
    L = [f"# Editorial Board briefing — {m['meeting_id']}", "",
         f"Executor: {m['executor']} · proposals NYW {m['proposal_count']['NYW']} / BZA {m['proposal_count']['BZA']} · scores are provisional decision support", "",
         "## Market intelligence summary", m["intelligence_summary"][:2500], "",
         "## Selected for production"]
    for r in chosen:
        L.append(f"- **{r['topic_id']} — {r['title']}** · {r['total_score']}/100 · {r['category']} · est. model USD {r['est_cost_usd'].get('model_usage', 0)}, paid USD {r['est_cost_usd'].get('paid_generation', 0)}")
        q = qa.get(r["topic_id"])
        if q and q.get("required_fixes"):
            L.append(f"  - QA required fixes: {'; '.join(q['required_fixes'][:3])}")
    if not chosen:
        L.append("- none met the bar")
    L += ["", "## Ranked shortlist", "| # | Topic | Brand | Cat | Score | Hard controls |", "|---|---|---|---|---|---|"]
    for r in short:
        L.append(f"| {r['rank']} | {r['title'][:70]} | {r['brand']} | {r['category']} | {r['total_score']} | {'; '.join(r['hard_control_hits']) or '—'} |")
    L += ["", "## Rejected / escalated"]
    for dcs in m["decisions"]:
        if dcs["decision"] in ("rejected", "escalated"):
            L.append(f"- {dcs['topic_id']} ({dcs['decision']}): {dcs['reasons'][0][:180]}")
    L += ["", "## Material disagreements"] + [f"- {x}" for x in m["disagreements"][:15]] or ["- none"]
    L += ["", "## Editorial risks"] + [f"- {x}" for x in m["risks"][:15]]
    L += ["", "## Data gaps"] + [f"- {x}" for x in m["data_gaps"][:8]]
    L += ["", "## Decisions requiring founder attention"] + [f"- {x}" for x in m["founder_attention"]]
    L += ["", "Full ranking: `scores.json` · decisions: `minutes.json` · debate: `debate/`"]
    (d / "briefing.md").write_text("\n".join(L) + "\n")


# ------------------------------------------------------------------ handoff
def handoff(a):
    d = ROOT / a.dir
    m = load_json(d / "minutes.json")
    props = {p["topic_id"]: p for p in proposals(d)}
    routes = {"NYW": ("05", "06"), "BZA": ("07", "08")}
    deadline = (dt.datetime.now(dt.timezone.utc) + dt.timedelta(days=3)).replace(microsecond=0).isoformat()
    for dcs in m["decisions"]:
        if dcs["decision"] not in ("selected", "founder-approved") or dcs.get("handoff_task_id"):
            continue
        p = props[dcs["topic_id"]]
        brief = d / "briefs" / f"{p['topic_id']}.md"
        brief.parent.mkdir(exist_ok=True)
        brief.write_text(f"# Approved editorial brief — {p['topic_id']}\n\n**{p['working_title']}** ({p['brand']}, {p['category']})\n\n"
                         f"Thesis: {p['thesis']}\n\nAudience: {p['target_audience']}\n\nWhy now: {p['why_now']}\n\n"
                         f"Research requirements: build a Master Intelligence Package from primary sources incl. "
                         + ", ".join(s['url'] for s in p['primary_sources']) + f"; original analysis: {p['original_analysis']}\n\n"
                         f"Narrative direction: hook — {p['hook']}\n\nCinematic direction: {p['cinematic_concept']}\n\n"
                         f"Languages: ja, en · Platforms: {', '.join(p['platforms'])}\n\n"
                         f"Budget: model ≈ USD {p['est_cost_usd'].get('model_usage', 0)}; paid generation USD 0 unless approved\n\n"
                         f"Risks to manage: {'; '.join(p['risks'])}\n\nBoard score {dcs['total_score']} · {'; '.join(dcs['reasons'][:2])}\n")
        cmd = ["python3", "tools/corp/corp.py", "task", "new", "--by", "21", "--dept", "00", "--brand", p["brand"], "--lang", "ja+en",
               "--platform", "multi", "--priority", "P2", "--status", "queued", "--deadline", deadline,
               "--objective", f"Produce board-selected topic {p['topic_id']}: {p['working_title']} — run the standard pipeline (02→03→{routes[p['brand']][0]}/{routes[p['brand']][1]}+04→16+platforms→20/01→03).",
               "--input", str(brief.relative_to(ROOT)), "--deliverable", "Child task tree per config/agent-routing.yaml standard_pipeline",
               "--accept", "All platform packages pass 03 final review", "--accept", "No publication without founder approval",
               "--approval", "Founder approval before dispatch while auto_dispatch=false", "--approval", "Any publication"]
        out = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        dcs["handoff_task_id"] = out
        print(f"{p['topic_id']} -> {out} ({brief.relative_to(ROOT)})")
    (d / "minutes.json").write_text(json.dumps(m, indent=2, ensure_ascii=False))


def founder_decision(a):
    d = ROOT / a.dir
    m = load_json(d / "minutes.json")
    for dcs in m["decisions"]:
        if dcs["topic_id"] == a.topic_id:
            dcs["decision"] = a.decision
            dcs["decided_by"] = "founder"
            dcs["decided_at"] = now()
            dcs["reasons"].insert(0, f"Founder: {a.reason}")
            break
    else:
        sys.exit("unknown topic")
    (d / "minutes.json").write_text(json.dumps(m, indent=2, ensure_ascii=False))
    print(f"{a.topic_id}: {a.decision}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = ap.add_subparsers(dest="c", required=True)
    p = s.add_parser("init"); p.add_argument("date"); p.add_argument("--type", default="daily", choices=["daily", "breaking", "weekly"]); p.set_defaults(fn=init)
    for name, fn in (("check", check), ("score", score)):
        p = s.add_parser(name); p.add_argument("dir"); p.set_defaults(fn=fn)
    p = s.add_parser("decide"); p.add_argument("dir"); p.add_argument("--select", nargs="*"); p.add_argument("--executor", default="21"); p.set_defaults(fn=decide)
    p = s.add_parser("handoff"); p.add_argument("dir"); p.set_defaults(fn=handoff)
    p = s.add_parser("decision"); p.add_argument("dir"); p.add_argument("topic_id"); p.add_argument("decision", choices=["founder-approved", "founder-rejected"]); p.add_argument("--reason", required=True); p.set_defaults(fn=founder_decision)
    a = ap.parse_args()
    r = a.fn(a)
    if a.c == "check" and r:
        sys.exit(1)


if __name__ == "__main__":
    main()
