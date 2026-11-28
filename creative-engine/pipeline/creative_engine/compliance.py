"""Ad-copy compliance lint: block unsubstantiated claims and invented testimonials."""
from __future__ import annotations

import re

from .brief import Brief
from .scripts import Script

RISKY_PATTERNS = [
    (r"#\s*1\b|number one|best[- ]selling|\bbest\b", "superlative claim"),
    (r"clinically|dermatologist|doctor[- ]recommended|scientifically|proven", "clinical/expert claim"),
    (r"\bcures?\b|\bheals?\b|\btreats?\b|\bprevents?\b", "medical claim"),
    (r"\b\d{1,3}\s?%|\b\d+x\b", "quantified claim"),
    (r"guarantee", "guarantee claim"),
]


def lint_script(script: Script, brief: Brief) -> list[str]:
    issues = []
    allowed = " ".join(brief.approved_claims + brief.approved_reviews + [brief.offer]).lower()
    for sc in script.scenes:
        for text in (sc.on_screen, sc.voiceover):
            if sc.role == "proof":
                if text.strip("“”") not in brief.approved_claims + brief.approved_reviews:
                    issues.append(f"{script.hypothesis_id}/{sc.role}: proof text not from approved claims/reviews")
                continue
            for pat, label in RISKY_PATTERNS:
                for m in re.finditer(pat, text, flags=re.I):
                    if m.group(0).lower() not in allowed:
                        issues.append(f"{script.hypothesis_id}/{sc.role}: {label} '{m.group(0)}' not in approved claims")
    return sorted(set(issues))
