#!/usr/bin/env python3
"""EP001 experiment A — "Derivation freedom".

Question: if you are allowed a handful of common "reading rules"
(digit sums, adjacent digit pairs, sums and differences of parts),
how often does a random everyday number "contain" 33 — and is 33
any more special than its neighbours?

Inputs are synthetic: uniformly random calendar dates, clock times,
and 4-digit numbers (street numbers, receipt totals in cents, etc.).
Deterministic: fixed seed, standard library only, zero cost.

Usage: python3 derivation_freedom.py [--n 100000] [--seed 33]
"""
import argparse, datetime, json, random

def digits(s): return [int(c) for c in s if c.isdigit()]

def readings(tokens):
    """tokens: list of digit strings, e.g. ['07','14','2026'].
    Returns {rule_name: set(values)} for each reading rule."""
    allds = "".join(tokens)
    vals = {}
    vals["digit_sum"] = {sum(digits(allds))}
    vals["adjacent_pair"] = {int(allds[i:i+2]) for i in range(len(allds)-1)}
    nums = [int(t) for t in tokens]
    vals["sum_of_parts"] = {sum(nums)} if len(nums) > 1 else set()
    vals["pairwise_difference"] = {abs(a-b) for i,a in enumerate(nums) for b in nums[i+1:]}
    vals["reverse_pair"] = {int(allds[i+1]+allds[i]) for i in range(len(allds)-1)}
    vals["part_digit_sum_concat"] = {int("".join(str(sum(digits(t))) for t in tokens[:2]))} if len(tokens) > 1 else set()
    return vals

RULE_ORDER = ["adjacent_pair","digit_sum","sum_of_parts","pairwise_difference","reverse_pair","part_digit_sum_concat"]

def sample(rng, kind):
    if kind == "date":
        d = datetime.date(1950,1,1) + datetime.timedelta(days=rng.randrange(365*80))
        return [f"{d.month:02d}", f"{d.day:02d}", f"{d.year}"]
    if kind == "time":
        return [f"{rng.randrange(1,13):02d}", f"{rng.randrange(60):02d}"]
    if kind == "four_digit":
        n = f"{rng.randrange(10000):04d}"
        return [n[:2], n[2:]]

def run(n, seed, targets):
    rng = random.Random(seed)
    out = {}
    for kind in ["date","time","four_digit"]:
        items = [readings(sample(rng, kind)) for _ in range(n)]
        out[kind] = {}
        for t in targets:
            curve = []
            for k in range(1, len(RULE_ORDER)+1):
                rules = RULE_ORDER[:k]
                hit = sum(1 for v in items if any(t in v[r] for r in rules))
                curve.append(round(hit/n, 4))
            out[kind][t] = curve
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=100000)
    ap.add_argument("--seed", type=int, default=33)
    a = ap.parse_args()
    targets = [11, 23, 27, 32, 33, 34, 37, 42]
    res = run(a.n, a.seed, targets)
    # Daily exposure: someone who glances at E everyday numbers (an even mix
    # of the three kinds) and allows all six rules. P(at least one "33").
    p33 = sum(res[k][33][-1] for k in res) / len(res)
    exposure = {E: round(1 - (1 - p33) ** E, 3) for E in (1, 10, 25, 50, 100)}
    print(json.dumps({"n": a.n, "seed": a.seed, "rules_in_order": RULE_ORDER,
                      "hit_rate_by_rules_allowed": res,
                      "mean_single_number_hit_rate_33_all_rules": round(p33, 4),
                      "p_at_least_one_33_per_day_by_numbers_seen": exposure}, indent=1))
