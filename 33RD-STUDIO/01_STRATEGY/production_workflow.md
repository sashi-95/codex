# Production workflow

One episode moves through 17 stages, matching its folders. A stage is complete only when its
deliverable exists, passes the stage gate, and the tracker is updated.

| # | Stage | Deliverable (template) | Gate | Paid? |
|---|---|---|---|---|
| 01 | Concept | `episode_concept.md` | Musashi approves logline, question, thread color | No |
| 02 | Research | `research_dossier.md` | Pre-registered experiment; counterarguments drafted | No |
| 03 | Sources | `source_register.csv` | No `unverified` rows in the script | No |
| 04 | Script | `narrative_structure.md`, `screenplay.md`, `voiceover_script.md` | Read-aloud timing within ±5%; copy rules pass | No |
| 05 | Storyboard | `storyboard.md` | Every scene has an image source decided (shoot / generate / type / archive) | No |
| 06 | Shot list | `shot_list.csv` | Costed; generation seconds totaled | No |
| 07 | Runway prompts | `runway_prompts.md` | Prompts reviewed against visual identity; no real people or marks | No |
| — | **Proof of concept** | 33-second opening cut | Musashi approves the look **before** full generation | **Yes — authorization required** |
| 08 | Generated images | files + `asset_register.csv` | Each logged with tool, model, prompt ID, plan | Yes |
| 09 | Generated videos | files + `asset_register.csv` | Same | Yes |
| 10 | Voiceover | recordings | −14 LUFS master, clean takes | No (own equipment) |
| 11 | Music | `music_and_sound_cues.md`, `copyright_clearance.md` | Every cue cleared | Maybe |
| 12 | Editing | `editing_timeline.md` | Picture lock | No |
| 13 | Quality control | `quality_control` six-perspective review | All blockers closed | No |
| 14 | Final export | master file | Tech spec pass | No |
| 15 | YouTube | `youtube_metadata.md` | Copy rules; AI disclosure set | **Publish authorization** |
| 16 | Ghost | `ghost_premium_article.md` | Fact parity with film; method and code included | **Publish authorization** |
| 17 | Social | `social_distribution.md` | Copy rules | **Publish authorization** |
| — | Post-release | `post_release_analysis.md` at day 7 and day 28 | Lessons recorded in tracker | No |

## Principles
- Real footage before generation: shoot the New York plates first; generate only what cannot be filmed.
- Generate at the lowest cost tier that answers the question (Turbo for exploration, higher tier only for final selects).
- Generation ratio budget: plan 4 seconds generated per second used. Track actual ratio per episode.
- Never generate before the storyboard is locked for that scene.

## Cadence
Season 01 target: one feature episode every 4 weeks once EP001 is released, with the next episode's research running in parallel with the current episode's edit.
