import json
import os
from pathlib import Path

import pytest

from creative_engine.brief import Brief, BriefError
from creative_engine.cli import run
from creative_engine.compliance import lint_script
from creative_engine.providers import PaidProviderBlocked, get_provider
from creative_engine.scripts import generate_scripts

BRIEFS = Path(__file__).resolve().parents[1] / "briefs"


def base(**kw):
    d = json.loads((BRIEFS / "spec_pet.json").read_text())
    d.update(kw)
    return d


def test_brief_requires_fields():
    with pytest.raises(BriefError, match="product"):
        Brief.from_dict(base(product=""))


def test_brief_rejects_bad_duration_and_color():
    with pytest.raises(BriefError):
        Brief.from_dict(base(duration_s=3))
    with pytest.raises(BriefError):
        Brief.from_dict(base(brand_colors=["red"]))


def test_three_distinct_hypotheses_match_duration():
    b = Brief.from_dict(base(duration_s=17))
    scripts = generate_scripts(b)
    assert [s.hypothesis_id for s in scripts] == ["H1", "H2", "H3"]
    assert len({s.angle for s in scripts}) == 3
    assert len({s.scenes[0].on_screen for s in scripts}) == 3  # distinct hooks
    for s in scripts:
        assert abs(s.duration - 17) < 0.01


def test_no_invented_testimonials_without_approved_reviews():
    scripts = generate_scripts(Brief.from_dict(base()))
    assert not any(sc.role == "proof" for s in scripts for sc in s.scenes)


def test_approved_review_used_and_lint_clean():
    b = Brief.from_dict(base(approved_reviews=["My lab finally eats slowly"]))
    h2 = generate_scripts(b)[1]
    assert any(sc.role == "proof" for sc in h2.scenes)
    assert lint_script(h2, b) == []


def test_lint_flags_unapproved_claims():
    b = Brief.from_dict(base(primary_benefit="clinically proven to cut eating speed 50%"))
    issues = [i for s in generate_scripts(b) for i in lint_script(s, b)]
    assert any("clinical" in i for i in issues)
    assert any("quantified" in i for i in issues)


def test_lint_allows_claims_customer_substantiated():
    b = Brief.from_dict(base(primary_benefit="slows eating 50%", approved_claims=["slows eating 50%"]))
    assert all(lint_script(s, b) == [] for s in generate_scripts(b))


def test_paid_providers_blocked(tmp_path, monkeypatch):
    with pytest.raises(PaidProviderBlocked):
        get_provider("video", "runway")
    monkeypatch.setenv("CE_ALLOW_PAID", "1")
    with pytest.raises(PaidProviderBlocked):  # env flag alone is not enough
        get_provider("video", "runway", tmp_path / "approvals.md")


def test_end_to_end_render_and_qa(tmp_path):
    ledger = tmp_path / "ledger.csv"
    rep = run(str(BRIEFS / "spec_pet.json"), str(tmp_path), "job1", str(ledger), founder_minutes=30)
    assert rep["all_passed"], json.dumps([d["qa"] for d in rep["deliverables"]], indent=1)
    assert len(rep["deliverables"]) == 3
    assert rep["delivery_status"].startswith("HELD")
    assert (tmp_path / "job1" / "job1_delivery_package.zip").exists()
    rows = ledger.read_text().splitlines()
    assert rows[0].startswith("date,job_id") and len(rows) == 1 + 3 + 3 + 1  # header + llm*3 + render*3 + labor
    assert ",0," in rows[1]  # actual_usd is zero for mock


def test_qa_detects_wrong_duration(tmp_path):
    from creative_engine.qa import check_render
    from creative_engine.render import render_script
    b = Brief.from_dict(base(duration_s=8))
    r = render_script(b, generate_scripts(b)[0], tmp_path)
    r["target_duration"] = 12
    q = check_render(r, [])
    assert not q["passed"] and not q["checks"]["duration_matches_script"]
