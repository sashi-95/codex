# Ten-perspective review — site v0.1.0 and business architecture
2026-12-13. Problems found → what was changed → what remains.

| # | Perspective | Found | Changed | Remains |
|---|---|---|---|---|
| 01 | Founder | Risk of the site speaking for Musashi with invented biography | About text uses only facts in the brief; bio placeholder left for him | Bio, logo, real images |
| 02 | Art director | Hero wordmark collided with the label (oldstyle 3s descend); paragraph rhythm doubled; head and body misaligned | Lining numerals in the wordmark, single spacing system, heads aligned to the reading column with titles extending right on wide screens | Real forest image may need a different focus and overlay strength |
| 03 | First-time visitor | Needs to know who, what, where within seconds | Hero states label, founder, themes, city; statement follows immediately | Featured film is "in production" — first visitors meet a promise, not a work. Launch with at least one finished piece (the 33-second film or an essay with images) |
| 04 | Core fan | Membership value must exceed "support" | Society lists concrete benefits; paid posts gated; member card for paid members | Weekly brief must exist before it is promised |
| 05 | Premium customer | $3,000 with no proof invites doubt; invented proof would be worse | Private page is specific about format, process, limits ("what it is not") and fee | Real credentials on About; sample follow-up document; terms |
| 06 | Skeptical reader | THE UNKNOWN beside expertise; any fabricated claim would cost everything | Editorial labels required; Private page links only to Intelligence; no testimonials, counts or press | Every new piece must keep the labels |
| 07 | Independent operator | Five tiers, objects, sessions, films, weekly brief: too much for one person at once | Launch scope cut to Free + Member; Inner Circle and Objects gated by criteria; Sovereign not recommended | Founder decision on Sovereign and cadence |
| 08 | Financial | Prices are fine; conversion is the unknown | KPI framework separates targets from actuals; unit economics listed | Ghost plan cost, Stripe fees to verify; conversion threshold rule (< 1% at 1,000 free) |
| 09 | Technical | Theme must survive Ghost upgrades and stay simple | No build step, no dependencies, GScan clean on Ghost 6, versioned theme names, deploy script with per-request JWT, secrets via env only | Integration tokens cannot list themes (403 in Ghost 6) — script handles it; live test pending |
| 10 | Long-term brand | Trends date fast | Timeless serif system, achromatic UI, colour only in work, no animation dependency | Revisit typography after first year of real content |
