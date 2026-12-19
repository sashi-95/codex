# 33RD — Editorial guidelines
v1 · 2026-12-13 · Supersedes conflicting lines in `writing_style.md` for site and newsletter copy;
`writing_style.md` still governs film narration specifics (pace, claim labels in scripts).

## 1. Language
English is the main language. Japanese editions are separate pieces, not machine copies;
they follow the same rules and are checked for factual parity (`.claude/agents/localization-reviewer` style).

## 2. Hard rules for all published copy
1. No question marks. No exclamation marks. No emoji.
2. First person singular, "I". Never "we", "our team", "the 33RD team".
3. No colon used to set up an explanation ("Here is the thing: …"). Colons are fine in times, ratios and titles of works.
4. Do not repeat contrast frames ("not X, but Y"; "it is not about X, it is about Y"). Once per piece at most.
5. No headline bait, no manufactured urgency, no flattery of the reader, no forced emotion.
6. Cut adjectives that do not change meaning. Prefer concrete nouns.
7. Vary sentence length deliberately. Leave room for the reader's interpretation.
8. Never invent the founder's personal experience. Mark gaps `[MUSASHI: …]` and do not publish with them.

## 3. Banned phrases
Unlock your potential · Join us today · Don't miss out · Game changer · Revolutionary · Transform your life ·
Limited time offer · Act now · Are you ready · Discover the power of · In today's fast-paced world ·
plus generic AI prose markers: delve, tapestry, testament to, in the realm of, navigate the complexities,
it's worth noting, ever-evolving, seamless, unleash, elevate, embark.
`tests/qa.js` checks the rendered site for the marketing list, "?" , "!" and emoji.

## 4. Kinds of statement (always distinguishable)
| Kind | How it reads |
|---|---|
| Fact | Stated plainly, linked or footnoted |
| Historical record | "The record shows…", with the record named |
| Scientific research | Study named with year; preprints called preprints |
| Personal interpretation | "I read this as…", "My view is…" |
| Religious or spiritual tradition | "Tradition holds…", "In the Gospel of Luke…" |
| Artistic creation | Clear from context; fiction is never mixed into a factual sentence |

## 5. Journal sections (tags)
INTELLIGENCE · CONSCIOUSNESS · SYMBOLISM · THE UNKNOWN · CREATION · STUDIO DIARY.
Studio Diary is built only from material Musashi provides (notes, photographs, voice memos).

## 6. Headlines and excerpts
- Headlines are noun phrases or plain statements. "The Number Did Not Find Me". "An Instrument".
- Every post has a custom excerpt of one sentence; it becomes the meta description.
- Titles of films keep their season form: "EP001 — The Weight of 33" in lists, "The Weight of 33" on the page.

## 7. Calls to action
One per page. Allowed forms: "Become a member", "Receive the free letters", "Request a session",
"Private Sessions", "About". Text links or a thin outlined button. Never a coloured fill.

## 8. Before publishing (checklist)
- [ ] Rules in §2 pass (run `node tests/qa.js` on the local preview, or search the draft for ? and !)
- [ ] Every factual sentence sourced; speculation labeled
- [ ] No `[MUSASHI:` placeholders
- [ ] Excerpt written; feature image alt text written
- [ ] AI-generated images disclosed in caption when realistic
- [ ] Founder approval for publication recorded
