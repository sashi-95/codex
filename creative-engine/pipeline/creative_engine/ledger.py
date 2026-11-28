"""Cost ledger: estimated (mock) vs actual spend, appended to finance/ledger.csv."""
from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

FIELDS = ["date", "job_id", "category", "item", "units", "unit", "est_usd", "actual_usd", "mock", "notes"]


def append(path: Path, rows: list[dict]) -> None:
    new = not path.exists()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        for r in rows:
            w.writerow({"date": date.today().isoformat(), **{k: r.get(k, "") for k in FIELDS if k != "date"}})


def job_cost_rows(job_id: str, usage, founder_minutes: float, founder_rate: float = 50.0) -> list[dict]:
    rows = [{"job_id": job_id, "category": "api", "item": f"{u.provider}:{u.operation}", "units": u.units,
             "unit": u.unit, "est_usd": u.est_cost_usd, "actual_usd": 0, "mock": u.mock,
             "notes": "mock provider - planning estimate only"} for u in usage]
    rows.append({"job_id": job_id, "category": "labor", "item": "founder review/edit", "units": founder_minutes,
                 "unit": "minute", "est_usd": round(founder_minutes / 60 * founder_rate, 2), "actual_usd": 0,
                 "mock": False, "notes": f"imputed at ${founder_rate}/h; not cash"})
    return rows
