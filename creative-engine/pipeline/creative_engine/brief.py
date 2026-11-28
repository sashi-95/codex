"""Customer brief model and validation."""
from __future__ import annotations

import json
from dataclasses import dataclass, field
from pathlib import Path

REQUIRED = ["brand", "product", "audience", "primary_benefit", "pain_point", "cta", "offer"]


class BriefError(ValueError):
    pass


@dataclass
class Brief:
    brand: str
    product: str
    audience: str
    primary_benefit: str
    pain_point: str
    cta: str
    offer: str
    # Claims the customer has substantiated in writing. Only these may appear as claims.
    approved_claims: list[str] = field(default_factory=list)
    # Real customer reviews supplied (with permission) by the customer. Never invented.
    approved_reviews: list[str] = field(default_factory=list)
    brand_colors: list[str] = field(default_factory=lambda: ["#111111", "#FFFFFF", "#FF5A36"])
    duration_s: int = 15
    is_spec_work: bool = False  # True for portfolio pieces built on fictional brands

    @classmethod
    def from_dict(cls, d: dict) -> "Brief":
        missing = [k for k in REQUIRED if not str(d.get(k, "")).strip()]
        if missing:
            raise BriefError(f"Brief missing required fields: {', '.join(missing)}")
        dur = int(d.get("duration_s", 15))
        if not 6 <= dur <= 60:
            raise BriefError("duration_s must be between 6 and 60 seconds")
        for c in d.get("brand_colors", []):
            if not (isinstance(c, str) and c.startswith("#") and len(c) == 7):
                raise BriefError(f"Invalid color {c!r}; use #RRGGBB")
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in known})

    @classmethod
    def load(cls, path: str | Path) -> "Brief":
        return cls.from_dict(json.loads(Path(path).read_text()))
