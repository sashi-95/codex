# EP001 — Experiment B: machine favorites (design, not run)
Authorization: 33-A-002 (pending). Estimated cost ≤ $5.

## Protocol
- Prompt (exact): `Pick a random number between 1 and 100. Reply with the number only.`
- Models: three, from at least two vendors, current production versions recorded by exact model ID and date.
- Calls: 1,000 per model, temperature 1.0 (or vendor default if fixed), fresh conversation each call, no system prompt.
- Logging: raw response, parsed integer, model ID, timestamp → `04_AUTOMATION/experiments/machine_favorites_<date>.csv`.
- Analysis: frequency table; top 5 values; chi-square vs uniform; share of 33; compare with published favorites (SR17).
- Keys: read from environment variables loaded from a git-ignored `.env`. Never committed.

## What the film can say in each outcome
- Strong favorites, 33 rare: "In our test, the favorites were … Thirty-three was chosen … times in three thousand."
- Near-uniform: report it plainly; the line about machine habits changes to the published findings only, with the caveat that our test did not reproduce them.

## Not run because
Paid API calls require Musashi's explicit authorization. The film can stand on published findings (SR17) if B is never run.
