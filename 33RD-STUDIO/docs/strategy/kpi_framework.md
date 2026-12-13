# KPI framework (internal only — never in the theme or public pages)
v1 · 2026-12-13

## Phase targets
| Phase | Paying members | MRR at $33 | ARR |
|---|---|---|---|
| PH1 The First 33 | 33 | $1,089 | $13,068 |
| PH2 | 333 | $10,989 | $131,868 |
| PH3 | 999 | $32,967 | $395,604 |
| PH4 | 3,333 | $109,989 | $1,319,868 |
| PH5 | 9,999 | $329,967 | $3,959,604 |
| PH6 | 20,000 | $660,000 | $7,920,000 |
Arithmetic only (members × $33 × 12). These are targets. Actuals are recorded separately and never overwrite targets.

## Metrics and sources
| Metric | Definition | Source |
|---|---|---|
| MRR / ARR | Active paid subscriptions normalised to month / year | Ghost Admin dashboard, Stripe |
| Net revenue | Gross − Stripe fees − refunds | Stripe |
| Paid conversion | New paid ÷ new free in period | Ghost members export |
| Churn | Cancelled paid ÷ paid at period start | Stripe |
| Retention | Paid members active after 3, 6, 12 months | Stripe cohorts |
| Revenue per member | Net revenue ÷ paid members | derived |
| CAC | Paid spend on acquisition ÷ new paid (organic = $0 spend, report separately) | ledger |
| Content production cost | Generation, assets, tools per piece | `01_STRATEGY/production_budget.csv` |
| Revenue per production hour | Net revenue ÷ logged production hours | time log (to be kept) |
| YouTube → Ghost conversion | Ghost signups with YouTube referrer ÷ YouTube views | Ghost member attribution, YouTube Studio |
| Free → paid | as above, by cohort | Ghost |
| Merchandise contribution margin | Price − cost of goods − fulfilment − fees | Objects ledger |
| Private session revenue | Sessions × $3,000 − fees | Stripe |

## Unit economics to verify before launch
- Stripe fee per $33 charge (≈ 2.9% + $0.30 → ≈ $1.26; verify current US pricing) → ≈ $31.74 net.
- Ghost(Pro) plan cost and whether the current plan allows paid memberships (public sources disagree; check Billing).
- Long-term personal asset goal: tracked in the founder's private finance records only.
