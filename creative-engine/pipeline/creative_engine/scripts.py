"""Generate three distinct creative hypotheses (scripts) from a brief."""
from __future__ import annotations

from dataclasses import dataclass, asdict

from .brief import Brief
from .providers import MockScriptProvider


@dataclass
class Scene:
    role: str          # hook | problem | demo | proof | offer | cta
    on_screen: str     # overlay text (short)
    voiceover: str     # VO / caption line
    seconds: float


@dataclass
class Script:
    hypothesis_id: str
    angle: str
    hypothesis: str    # testable statement: who, what message, expected effect
    scenes: list[Scene]

    @property
    def duration(self) -> float:
        return round(sum(s.seconds for s in self.scenes), 2)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["duration"] = self.duration
        return d


def _split(total: float, weights: list[float]) -> list[float]:
    s = sum(weights)
    out = [round(total * w / s, 2) for w in weights]
    out[-1] = round(total - sum(out[:-1]), 2)
    return out


def generate_scripts(b: Brief, provider: MockScriptProvider | None = None) -> list[Script]:
    provider = provider or MockScriptProvider()
    T = float(b.duration_s)

    # H1: Problem -> Agitate -> Solve
    t = _split(T, [2, 3, 5, 3, 2])
    h1 = Script("H1", "Problem/Solution",
                f"{b.audience} who feel '{b.pain_point}' will stop scrolling for a pain-first hook "
                f"and click when shown {b.product} as the fix.",
                [Scene("hook", f"Still dealing with {b.pain_point}?", f"Still dealing with {b.pain_point}?", t[0]),
                 Scene("problem", "You've tried everything.", f"You've tried everything, and it's still {b.pain_point}.", t[1]),
                 Scene("demo", f"Meet {b.product}", f"Meet {b.product} by {b.brand}: {b.primary_benefit}.", t[2]),
                 Scene("offer", b.offer, b.offer, t[3]),
                 Scene("cta", b.cta, b.cta, t[4])])

    # H2: Demo / show-don't-tell (proof only from approved reviews or claims)
    proof = b.approved_reviews[0] if b.approved_reviews else (b.approved_claims[0] if b.approved_claims else None)
    weights = [2, 6, 3, 2] if proof else [2, 8, 3]
    t = _split(T, weights)
    scenes = [Scene("hook", f"Watch this: {b.product}", f"Here's what {b.product} actually does.", t[0]),
              Scene("demo", b.primary_benefit.capitalize(), f"{b.primary_benefit.capitalize()}, in seconds.", t[1])]
    if proof:
        scenes.append(Scene("proof", f"“{proof}”", proof, t[2]))
    scenes.append(Scene("cta", b.cta, f"{b.cta} at {b.brand}.", t[-1]))
    h2 = Script("H2", "Product Demo",
                f"{b.audience} respond better to seeing {b.product} in use than to being told about it.",
                scenes)

    # H3: Offer-led / urgency
    t = _split(T, [3, 4, 5, 3])
    h3 = Script("H3", "Offer-Led",
                f"Leading with the offer ('{b.offer}') lowers purchase hesitation for {b.audience} "
                f"and lifts click-through versus benefit-led hooks.",
                [Scene("hook", b.offer, f"{b.offer}. Here's why it matters.", t[0]),
                 Scene("problem", f"No more {b.pain_point}", f"No more {b.pain_point}.", t[1]),
                 Scene("demo", b.primary_benefit.capitalize(), f"{b.product}: {b.primary_benefit}.", t[2]),
                 Scene("cta", b.cta, b.cta, t[3])])

    for s in (h1, h2, h3):
        provider.complete("script", s.to_dict())
    return [h1, h2, h3]
