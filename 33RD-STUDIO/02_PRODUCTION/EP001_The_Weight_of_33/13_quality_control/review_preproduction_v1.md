# EP001 — Six-perspective review of pre-production package, v1 → draft 2
Reviewer: Claude (all six seats) · 2026-12-13 · Deliverables: concept, dossier, source register, screenplay, VO script, storyboard, shot list, Runway prompts, PoC plan, budget

Findings are listed with what was changed **before** presenting. Open items remain open.

## Film director
| # | Finding | Severity | Action |
|---|---|---|---|
| D1 | Draft 1 placed narration over too-short scenes (scene 5: 59 words in 25 s; scene 22: 88 words in 30 s; scene 26: 72 words in 35 s) | BLOCKER | **Fixed**: retimed scenes 4/5, 22/23, 24–26 and trimmed lines; automated check now passes (every scene ≤ 90% speech fill) |
| D2 | Opening VO line 4 overlapped the 0:31 silence | MAJOR | **Fixed**: VO enters at 0:18 as a J-cut; ends by ~0:31; silence 0:31–0:33 holds |
| D3 | Long AI shots (20–35 s) would expose morphing artifacts | MAJOR | **Fixed**: long generated shots use a 10 s clip slowed, or generated stills with motion in the edit (S023, S036, S038) |
| D4 | Act II is dense with five named studies in 4.5 minutes; risk of lecture | MAJOR | Open: test in rough cut; candidate cut is Conrad (S023) if pacing drags |
| D5 | The S013 spine may not show exactly 33 segments | MINOR | **Fixed**: narration no longer depends on a visible count; note in prompt |

## Skeptical researcher
| # | Finding | Severity | Action |
|---|---|---|---|
| R1 | Draft 1 said 32 and 34 "appear at least as often" as 33; data show 34 is slightly below 33 for dates (6.47% vs 6.82%) | BLOCKER | **Fixed**: "Thirty-two appears more often in every set. Thirty-four appears about as often, or more." |
| R2 | Draft 1 said one rule gives "one to three percent"; dates give 0.57% | MAJOR | **Fixed**: "at most three percent" |
| R3 | Draft 1 claimed 37 and 73 are what people pick "to seem random"; sources conflict (Veritasium poll vs The Grapes of Math) | BLOCKER | **Cut** (SR21) |
| R4 | Gorilla study proportion not verified | MAJOR | **Fixed** to "many of the viewers" until the paper is opened |
| R5 | Five sources unverified (SR03b, SR06, SR08, SR12, SR14); most others confirmed via search summaries only | BLOCKER for script lock | Open: every primary must be opened and quoted before lock (research_methodology §6) |
| R6 | Experiment A's rules are chosen by us; "50 numbers a day" is an assumption | MAJOR | **Fixed**: stated as limitation in dossier; narration says "glance at fifty numbers", a conditional, not a measurement |
| R7 | "I ran a test" is untrue unless Musashi runs it | BLOCKER | **Fixed**: `[MUSASHI]` note to re-run and screen-record before recording |
| R8 | The episode risked becoming one-sided debunking | MAJOR | **Kept**: hot-hand reversal (SR15) as counter-counterargument; coda labeled interpretation |

## American audience member
| # | Finding | Severity | Action |
|---|---|---|---|
| A1 | "Scottish Rite" and "apophenia" unfamiliar | MINOR | Each is defined in one clause in the line itself |
| A2 | First 20 seconds must give a concrete hook | MAJOR | Three real 33s (clock, receipt, train) inside 0:10–0:20 |
| A3 | Kennedy line could feel like bait | MAJOR | Framed as "stories that travel without sources" and resolved in the same scene |

## Premium subscriber
| # | Finding | Severity | Action |
|---|---|---|---|
| P1 | Nothing yet that only members get | MAJOR | Open: Ghost article should carry full method, code walkthrough, raw results, Experiment B data if run, and the list of 33s that were researched and cut |

## Creative producer
| # | Finding | Severity | Action |
|---|---|---|---|
| C1 | 220 s of real NYC footage needs about two shoot days | MINOR | Shoot plan: night (S003, S005, S010, S011, S020, S025) and day (S014, S016, S021, S027, S035) |
| C2 | 158 s of animation (charts, map, diagrams) is real work for one person | MAJOR | Open: decide tool (Keynote/After Effects/Blender/code-generated charts). Charts can be generated from the results JSON by script |
| C3 | Record shop or turntable access for S016 | MINOR | Use own or a friend's; no commercial label art |

## Financial controller
| # | Finding | Severity | Action |
|---|---|---|---|
| F1 | Draft 1 included Gen-4 re-render in the PoC (924 credits) which exceeds a Standard month (625) | BLOCKER | **Fixed**: PoC uses Turbo only, 420 credits; Gen-4 finishing is a separate optional line (B-004b, skip by default) |
| F2 | Video generation for long held shots is wasteful | MAJOR | **Fixed**: stills for S023, S036, S038 |
| F3 | Generated material share: 136 s of 780 s on screen from 71 s of unique generated clips; real footage carries 220 s at $0 | — | Recorded; supports brand rule "real New York first" |
| F4 | Total generation estimate EP001: 1,644 credits exploration (≈ one Runway Pro month) + optional 1,278 finishing | — | Prices to verify on purchase day; nothing purchased |
| F5 | Experiment B adds ≤ $5 but the film works without it | MINOR | Pending 33-A-002; optional |

## Contradictions checked
- Brand says "do not use AI to fake the real city": no generated shot depicts New York. ✔
- Brand says no question marks in published copy: screenplay, VO script and concept checked, 0 found. ✔
- Brand says Musashi's voice is never synthesized: VO plan uses his recordings only. ✔
- 33-second opening: shot list tiles 0:00–0:33 exactly (S001–S008). ✔
