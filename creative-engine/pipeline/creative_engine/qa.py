"""Automated QA gate for rendered ads. Produces pass/fail evidence per deliverable."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from .render import SAFE, W, H

DUR_TOL = 0.25


def probe(path: str) -> dict:
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                       capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def check_render(result: dict, lint_issues: list[str]) -> dict:
    checks = {}
    p = Path(result["video"])
    checks["file_exists"] = p.exists() and p.stat().st_size > 10_000
    info = probe(str(p)) if checks["file_exists"] else {"streams": [], "format": {}}
    v = next((s for s in info["streams"] if s["codec_type"] == "video"), {})
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), {})
    checks["resolution_1080x1920"] = (v.get("width"), v.get("height")) == (W, H)
    checks["codec_h264_yuv420p"] = v.get("codec_name") == "h264" and v.get("pix_fmt") == "yuv420p"
    checks["has_audio_track"] = bool(a)
    dur = float(info["format"].get("duration", 0))
    checks["duration_matches_script"] = abs(dur - result["target_duration"]) <= DUR_TOL
    checks["under_meta_size_limit_4GB"] = p.exists() and p.stat().st_size < 4 * 1024 ** 3
    in_safe = all(SAFE["left"] <= x0 and x1 <= SAFE["right"] and SAFE["top"] <= y0 and y1 <= SAFE["bottom"]
                  for sc in result["layout"] for (x0, y0, x1, y1) in sc["text_boxes"])
    checks["text_inside_safe_zone"] = in_safe
    checks["compliance_lint_clean"] = not lint_issues
    return {"video": str(p), "duration_s": round(dur, 2), "checks": checks,
            "lint_issues": lint_issues, "passed": all(checks.values())}
