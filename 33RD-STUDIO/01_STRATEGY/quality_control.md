# Quality control — six-perspective review

Every deliverable (concept, script, shot list, cut, metadata, article) is reviewed from six seats.
Record findings in the episode's `13_quality_control/` folder as `review_<deliverable>_v<n>.md`.
Severity: **BLOCKER** (must fix before next stage), **MAJOR** (fix before release), **MINOR** (optional).

| Seat | Question it asks | Typical blockers |
|---|---|---|
| Film director | Does every shot earn its place. Does the rhythm hold. | Shots without purpose; opening not exactly 33 s; illustrative AI filler |
| Skeptical researcher | Is every claim classed, sourced, and countered where extraordinary. | Unverified facts; tradition stated as fact; missing base rate; cherry-picked studies |
| American audience member | Is it clear without prior knowledge. Is any reference too insider or too foreign. | Unexplained jargon; slow first 2 minutes; muddy audio |
| Premium subscriber | Is there something here worth paying for beyond the free video. | Ghost article repeats the script; no method, data or depth |
| Creative producer | Can one person make this on schedule. Is the scope realistic. | Shots requiring locations, permits or crew not available; untracked dependencies |
| Financial controller | Is every paid item necessary and the cheapest adequate option. | Generation for shots that could be filmed; plan tier above need; unlicensed assets |

## Copy checks (automatic before any publish step)
- `grep -n '?' <published copy files>` returns nothing.
- `grep -n '!' <published copy files>` returns nothing, or each instance is justified.
- Banned phrases list from `00_BRAND/writing_style.md` absent.
- `[MUSASHI:` placeholders absent.

## Technical checks (final export)
- 3840×2160 or 1920×1080, 23.976 or 24 fps, H.264 / ProRes master as decided.
- Audio −14 LUFS integrated, ≤ −1 dBTP.
- Captions: English SRT, timed, checked by a human.
- AI disclosure: YouTube "altered or synthetic content" set to Yes whenever generated imagery could be taken as real.
