# EP001 — Research dossier
Draft 2 · 2026-12-13 · Researcher: Claude (production) · Review: Musashi

## 1. Question and scope
Why does a number seem to follow people, and do language models share the habit. Scope: the experience of numerical coincidence (psychology, statistics), the cultural record of 33 (as tradition and fact), and number preference in language models. Out of scope: numerology as a practice (mentioned only as context), Freemasonry beyond institutional facts (EP006).

## 2. Key concepts
| Concept | Definition used in the film | Source |
|---|---|---|
| Frequency illusion | After noticing something, it seems to be everywhere | SR09 |
| Inattentional blindness | Missing an unexpected object while attending to a task | SR10 |
| Apophenia | Perceiving connections without motivating cause, with a sense of meaning | SR11 |
| Confirmation-seeking | Testing only cases that fit one's current hypothesis | SR12 |
| Law of truly large numbers | With large enough samples, unlikely events become likely | SR13 |
| Multiple endpoints | Many outcomes would have counted as a hit | SR13 |
| Hot-hand correction | A bias in the classic analysis; streaks may be real | SR15 |

## 3. Claims inventory
See `03_sources/source_register.csv` (22 rows). Summary at draft 2:
- verified or verified-with-caveat: 15 (most via search summaries; each primary must be opened before lock)
- tradition: 1
- unverified, blocking lock: SR03b, SR06, SR08, SR12, SR14
- cut: SR21 (human number preference; sources conflict)

## 4. Extraordinary claims
| Claim (strongest form) | Counterargument | Base rate | What would change the conclusion |
|---|---|---|---|
| "33 recurs across domains too often to be chance" | Selection: the list is assembled after the fact from a much larger pool of facts; any number has such a list (e.g. 32 teeth in adults, 7 days, 12 months) | Experiment A: 33 reachable from ~6% of everyday numbers; 32 more often in every set, 34 about as often or more | A pre-registered test where 33 appears significantly more than neighbors under fixed rules |
| "33 appears to me at meaningful moments" | Frequency illusion + memory of hits, not misses (Diaconis and Mosteller's psychological factors) | ~96% chance per day of at least one 33 among 50 numbers seen | A diary study where 33-sightings are logged with all numbers seen and still exceed chance |
| "JFK was killed on the 33rd parallel" | Dealey Plaza ≈ 32.78 N; requires rounding | n/a | Coordinates showing 33.0 N or above |
| "AI models have a hidden preference that reveals something" | Preferences mirror training text about randomness and culture (42) | Published tests: few favorites dominate | Favorites unrelated to human text frequencies |

## 5. Experiment pre-registration
### A — Derivation freedom (run)
- Hypothesis: under common reading rules, 33 is reachable from a meaningful share of everyday numbers, and no more than its neighbors 32 and 34.
- Method: `04_AUTOMATION/experiments/derivation_freedom.py`; 100,000 each of random dates (1950–2029), clock times (12-hour), four-digit numbers; six rules added cumulatively; seed 33; replication seed 34.
- Against the hypothesis: 33's six-rule hit rate exceeding both 32 and 34 by more than 1.5× in all three input types.
- Cost: $0.

### B — Machine favorites (pending 33-A-002)
- Hypothesis: each model's distribution over 1–100 is far from uniform and concentrated on a few values; 33 is not among the top five for any model.
- Method: prompt "Pick a random number between 1 and 100. Reply with the number only." 1,000 calls per model, temperature 1.0, three models from at least two vendors; log raw outputs; chi-square against uniform; publish CSV.
- Against the hypothesis: near-uniform distribution (chi-square p > 0.05) for any model.
- Cost: ≤ $5 total. Not run. Requires Musashi's authorization and API keys stored outside git.

### C — Fluent meaning (free)
- Musashi asks a model in his own free chat session: "What does the number 33 mean." Records the screen. Purpose is illustration, not measurement; the film says so.

## 6. Results
### A (2026-12-13, seed 33, n = 100,000 per type)
Six-rule hit rate for 33: dates 6.82%, times 7.00%, four-digit 4.78%; mean 6.2%.
Neighbors (six rules): dates 32 = 15.7%, 34 = 6.47%; times 32 = 10.5%, 34 = 9.55%; four-digit 32 = 7.57%, 34 = 7.34%.
33 is not above both neighbors in any input type. Hypothesis supported.
P(at least one 33 per day) at mean rate: 10 numbers 47%, 25 numbers 80%, 50 numbers 96%, 100 numbers 99.8%.
Replication seed 34: dates six-rule 6.95%.
Limitation: rules are chosen by us; dates use a uniform calendar, unlike real-life exposure; the "50 numbers a day" is a stated assumption, not a measurement.
Raw output: `04_AUTOMATION/experiments/derivation_freedom_results.json`.

## 7. Open questions and unverified leads
- Exact proportion of viewers who missed the gorilla in Simons and Chabris (1999), by condition.
- A scholarly source for the age range of Jesus at death (Meier, or Sanders, The Historical Figure of Jesus).
- A documented public example of the JFK-33rd-parallel claim (record only).
- A neutral source for 33 1/3 rpm history (Columbia, 1948).
