"""Provider interfaces. Only mock providers are enabled.

Paid providers are deliberately unimplemented and hard-gated: enabling one requires
an explicit founder approval record AND an env flag. This module never reads API keys.
"""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


class PaidProviderBlocked(PermissionError):
    pass


@dataclass
class UsageRecord:
    provider: str
    operation: str
    units: float
    unit: str
    est_cost_usd: float
    mock: bool


class MockScriptProvider:
    """Deterministic template-based copywriter (stands in for an LLM)."""
    name = "mock-llm"
    est_cost_per_call = 0.02  # planning estimate for a real LLM call, NOT charged

    def __init__(self):
        self.usage: list[UsageRecord] = []

    def complete(self, operation: str, payload: dict) -> dict:
        self.usage.append(UsageRecord(self.name, operation, 1, "call", self.est_cost_per_call, True))
        return payload  # templates are applied in scripts.py; the mock just records usage


class MockVideoProvider:
    """Stands in for a generative video / avatar API. Rendering is done locally."""
    name = "mock-video"
    est_cost_per_second = 0.50  # planning estimate for a real gen-video API, NOT charged

    def __init__(self):
        self.usage: list[UsageRecord] = []

    def record_render(self, seconds: float) -> None:
        self.usage.append(UsageRecord(self.name, "render", seconds, "second",
                                      round(seconds * self.est_cost_per_second, 2), True))


def get_provider(kind: str, name: str = "mock", approvals_file: str | Path | None = None):
    if name == "mock":
        return MockScriptProvider() if kind == "script" else MockVideoProvider()
    approved = approvals_file and Path(approvals_file).exists() and \
        f"APPROVED paid-provider:{name}" in Path(approvals_file).read_text()
    if os.environ.get("CE_ALLOW_PAID") != "1" or not approved:
        raise PaidProviderBlocked(
            f"Paid provider '{name}' is blocked. Requires founder approval record "
            f"'APPROVED paid-provider:{name}' and CE_ALLOW_PAID=1.")
    raise NotImplementedError(f"Provider '{name}' not implemented yet (pending approval & selection).")
