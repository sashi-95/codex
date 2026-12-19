# Research methodology

## 1. Claim classes
Every claim in a script, article or caption is tagged with exactly one class in the episode's source register.

| Class | Definition | Minimum evidence |
|---|---|---|
| VERIFIED FACT | Checkable against a primary or authoritative secondary source | 1 primary source, or 2 independent authoritative secondary sources |
| HISTORICAL TRADITION | What a text, religion, order or culture holds to be true | The text or institution itself, cited; plus a scholarly source on its status |
| INTERPRETATION | Musashi's reading | Labeled as his in the copy; logic stated |
| ARTISTIC FICTION | Images, scenes and hypotheticals made for the film | Clear from context; never mixed into factual sentences |
| UNCERTAIN | Evidence conflicts or is absent | Both sides cited; copy says it is unsettled |

## 2. Source hierarchy
1. Primary: original papers, official records, statutes, the text of a tradition, datasets, institutional pages about themselves (for what they say, not for whether it is true).
2. Authoritative secondary: peer-reviewed reviews, university press books, encyclopedias with editorial control (Britannica, Stanford Encyclopedia of Philosophy), museum and archive catalogs.
3. Journalism from outlets with corrections policies.
4. Wikipedia, blogs, Substack, YouTube, forums: **leads only**. Never the cited source for a VERIFIED FACT. Follow them to the primary.

## 3. Extraordinary claims
A claim is extraordinary if it implies a hidden cause, a supernatural cause, a statistical anomaly, or an intention behind a pattern.
For each one the source register records:
- the strongest form of the claim and who makes it
- the best available counterargument with a research source
- the base rate (how often would this happen by chance) where one can be computed
- what evidence would change the conclusion

## 4. Fact-check procedure (before script lock)
1. Extract every factual sentence from the script into the source register (one row each).
2. Open each source. Record the exact page, section or timestamp. Quote ≤ 25 words.
3. Mark status: `verified` / `verified-with-caveat` / `tradition` / `disputed` / `unverified` / `cut`.
4. Any `unverified` row blocks script lock. Either verify, rephrase as uncertain, or cut.
5. Numbers are re-derived where possible (e.g. arithmetic, dates). Record the calculation.

## 5. Experiments
- Must be reproducible by a viewer: method, inputs, code and seed published on Ghost.
- Pre-register the hypothesis and the result that would count against it, in the research dossier, before running.
- Report the result whatever it is. A null result is a result.
- Experiments that call paid AI APIs need authorization (see `authorizations.md`) and a cost estimate.

## 6. Status of web research done by Claude
Claude's searches return summaries. A summary is a lead. Before lock, each VERIFIED FACT source must be opened and the quoted passage confirmed; the register column `opened_and_checked` records who did it and when.
