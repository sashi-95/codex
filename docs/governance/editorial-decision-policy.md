# Editorial decision policy

**AI proposes. AI debates. AI produces. Musashi governs.**

## Authority
| Decision | Board (autonomous) | Founder |
|---|---|---|
| Daily intelligence, proposals, evaluation, scoring, ranking | ✅ | may override any |
| Selecting up to 4 long-form topics ≥ 65 points with no hard-control hit | ✅ (recorded as `selected`) | may approve, reject, re-prioritize |
| Creating queued production tasks and briefs | ✅ | — |
| Dispatching production to departments | only if `auto_dispatch: true` | ✅ (/approve-topic) |
| Any paid generation / spend > `spend_limit_usd_per_day` (currently USD 0) | ❌ | ✅ |
| Sensitive topics, unresolved factual disputes, material legal/copyright risk | ❌ escalate | ✅ |
| External publication on any platform | ❌ | ✅ always, via approval queue |

## Hard controls (not overridable by score)
QA veto → rejected. Legal/copyright flag, sensitive topic, or paid spend over limit → escalated to founder. See `config/topic-scoring.yaml`.

## Quotas
Targets are ceilings. If fewer than 4 topics clear the bar, fewer are selected. Portfolio mix (40/30/20/10) is a balancing preference applied over a rolling week, not a quota.

## Learning
Measured performance (CTR, retention, watch time, conversions, revenue per topic, cost, longevity, by language/platform) is recorded in `headquarters/editorial/performance.csv`. Weekly planning compares predictions with actuals and proposes calibration; weight changes need founder approval. Accuracy and credibility constraints are never relaxed to improve engagement.

## Founder intervention
The founder can at any time: /approve-topic, /reject-topic, add a priority topic (the board must evaluate it but cannot veto the founder except by recording QA objections), change schedules or targets.
