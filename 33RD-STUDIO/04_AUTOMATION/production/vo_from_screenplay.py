#!/usr/bin/env python3
"""Regenerate an episode's voiceover_script.md from its screenplay.md (the master).
Usage: python3 vo_from_screenplay.py 02_PRODUCTION/EP001_The_Weight_of_33"""
import re, sys, os
ep = sys.argv[1]
t = open(os.path.join(ep, "04_script", "screenplay.md")).read()
title = t.splitlines()[0].replace("· Screenplay (English)", "· Voiceover script").lstrip("# ").strip()
rows = []; n = 0
for b in re.split(r"^SCENE ", t, flags=re.M)[1:]:
    h = b.splitlines()[0]; tc = re.search(r"\[(\d+:\d\d)–", h).group(1)
    c = re.search(r"CLAIMS? ([C0-9, ]+)", h); claims = c.group(1).strip() if c else ""
    for tag, text in re.findall(r"^VO([^:]*?):\s*(.*)$", b, re.M):
        n += 1; mark = tag.replace("(MUSASHI)", "").strip() or tc
        rows.append((n, mark, text, claims))
words = sum(len(r[2].split()) for r in rows)
out = [f"# {title}", "",
       f"{words} words · ≈{words/130:.1f} min of speech at 130 wpm. The rest of the runtime is silence, sound and music by design.",
       "Generated from `04_script/screenplay.md` by `04_AUTOMATION/production/vo_from_screenplay.py`. Edit the screenplay, then regenerate.", "",
       "Recording: Musashi Ide, own voice, close and dry. Three takes per line. Master −14 LUFS integrated, ≤ −1 dBTP.",
       "Before recording: resolve every `[MUSASHI: …]` note in the screenplay.", "",
       "| Line | Timecode in | Text | Breath / pause | Emphasis | Claim IDs |", "|---|---|---|---|---|---|"]
out += [f"| {n:02d} | {m} | {x} | pause 1 s after | | {c} |" for n, m, x, c in rows]
open(os.path.join(ep, "04_script", "voiceover_script.md"), "w").write("\n".join(out) + "\n")
print(f"{len(rows)} lines, {words} words")
