#!/usr/bin/env python3
"""Source of truth for EP001 shots. Writes shot_list.csv and storyboard.md,
checks that timecodes tile 0:00-13:00 with no gap or overlap, and totals cost.
Cost basis (ESTIMATE, verify before purchase): Runway Gen-4 Turbo 5 credits/s,
Gen-4 12 credits/s; USD per credit approximated at 0.01 (API rate seen 2026-12-13)."""
import csv, os, sys
EP = os.path.join(os.path.dirname(__file__), "..", "..", "02_PRODUCTION", "EP001_The_Weight_of_33")
USD_PER_CREDIT = 0.01
RATIO = 4          # seconds generated per second used (exploration)
TURBO, GEN4 = 5, 12
# method: shoot | gen_video | gen_still | type | archive | screen | animate | reuse
S = [
# id, scene, in, out, desc, method, move, framing, light, sound, ref, assets, location
("S001","Cold open",0,6,"White birch forest in fog. One ochre thread stretched between two trunks at chest height.","gen_video","Locked-off","Wide, centered, symmetric; thread on horizontal third","Overcast, shadowless, high key, cool cast","Silence 0:00-0:04, then a faint low hum","Museum-still symmetry; long-take patience","Runway clip; thread color ochre #B8893A","n/a"),
("S002","Cold open",6,10,"Macro of the thread's fibers under tension, a single drop of condensation.","gen_video","Very slow push-in","Extreme close-up, shallow focus","Soft diffused","Hum continues; one fiber creak","Macro nature photography quality","Runway clip","n/a"),
("S003","Cold open",10,13,"A real public digital clock in New York reading 3:33.","shoot","Locked-off","Close, slightly off-center","Available light","City room tone","Observational realism","Phone or camera; tripod-free","Subway station or street clock (Manhattan)"),
("S004","Cold open",13,16,"A paper receipt on a counter; the total ends in .33 (artistic fiction prop, labeled in clearance).","shoot","Locked-off top-down","Insert","Practical warm light","Paper rustle","Still-life insert","Real receipt from an actual purchase; blur store name","Musashi's desk"),
("S005","Cold open",16,20,"Side of a train or bus passing; a vehicle number containing 33 slides through frame.","shoot","Static camera, subject moves through","Medium, lateral","Night, mixed sodium and LED","Brake squeal, doppler","Observational realism","Patient waiting for a real number","Elevated subway or bus stop (outer boroughs)"),
("S006","Cold open",20,26,"The white forest again; now many ochre threads connect many trunks into a web.","gen_video","Slow lateral track","Wide","Overcast high key","Hum rises one step","Symmetry broken by the web","Runway clip; image-to-video from S001 still","n/a"),
("S007","Cold open",26,31,"One thread pulls taut toward camera; the forest recedes.","gen_video","Dolly back","Wide to wider","Overcast; slight darkening","Hum peaks then cuts","Tension without spectacle","Runway clip","n/a"),
("S008","Cold open",31,33,"Black.","type","None","Black frame","None","Silence 2 s","Negative space","None","n/a"),
("S009","Title",33,40,"Title card: 33RD / EP001 / THE WEIGHT OF 33.","type","None","Centered type, letter-spaced","Off-white on ink","Single low tone at exactly 0:33, decays","Restraint","Licensed typeface","n/a"),
("S010","Act I",40,52,"Musashi walks away from camera down an avenue at night; face not needed.","shoot","Handheld follow, stabilized in camera","Medium-wide from behind","Night, storefront spill","Footsteps, traffic bed","Essay-film first person","Second operator or tripod timer; or cut to POV","Manhattan avenue"),
("S011","Act I",52,60,"The feeling: 3:33 on a clock, held until the minute changes to 3:34.","shoot","Locked-off","Close","Available","Room tone; the moment the digit changes","Duration as meaning","Real clock filmed in real time","Same as S003 or a home clock"),
("S012","Act I",60,95,"Text of Luke 3:23 (King James Version, public domain) over the forest plate.","reuse","Slow digital push on still","Type centered over plate","Plate from S001","Silence under VO","Typography on negative space","KJV text; S001 still frame","n/a"),
("S013","Act I",95,115,"A spine rendered as a white sculptural column of 33 segments among birch trunks (abstract, not a medical image).","gen_video","Slow orbit","Medium","Overcast","Low hum","Sculpture in landscape","Runway clip; 10 s generated, slowed","n/a"),
("S014","Act I",115,135,"Exterior of a Masonic building in Manhattan, filmed from the public sidewalk.","shoot","Slow tilt up","Wide, frontal","Late afternoon","Street sound","Architectural frontal","Public-sidewalk filming only; no signage close-ups implying endorsement","Manhattan (e.g. West 23rd Street Masonic Hall exterior)"),
("S015","Act I",135,150,"Page of Newton's 1701 Philosophical Transactions paper; the line where water begins to boil at 33 highlighted.","archive","Slow push","Insert","Flat scan light","Paper texture SFX","Archive as evidence","Public-domain scan; record provenance","Royal Society archive / public library scan"),
("S016","Act I",150,165,"A long-playing record turning at 33 1/3 rpm, label blank or own record.","shoot","Locked-off overhead","Close","Single lamp","Needle drop, surface noise","Tactile realism","Own turntable or a friend's; no visible commercial label art","Home"),
("S017","Act I",165,175,"Periodic table cell: 33 As, Arsenic.","type","None","Centered","Off-white on ink","Silence","Clean data typography","None","n/a"),
("S018","Act I",175,195,"In a white void, ochre threads connect a floating clock, a vertebra, a record and a page.","gen_video","Slow drift","Wide","High key","Hum and faint string harmonics","Surreal still-life","Runway clip; image-to-video from a generated still","n/a"),
("S019","Act I",195,225,"Map of Dallas; latitude line at 32.78 N; the number rounds up to 33 on screen.","animate","Slow zoom on map","Map full frame","Flat","Silence then one click on the rounding","Data cartography","Public-domain USGS map; in-house animation","n/a"),
("S020","Act I",225,240,"High angle on a Manhattan crosswalk; people as small moving shapes, not identifiable.","shoot","Locked-off high angle","Wide","Dusk","Crosswalk signal chirps","Distance and pattern","Public vantage point (bridge, overpass, park terrace)","Manhattan"),
("S021","Act II",240,270,"Musashi's hand underlines 'frequency illusion' in a notebook; type card: Arnold Zwicky, 2005.","shoot","Locked-off top-down","Insert","Desk lamp","Pen on paper","Handmade research","Own notebook","Home"),
("S022","Act II",270,305,"Original abstract animation: dots pass a ball; a large dark shape crosses unnoticed (not the 1999 study footage).","animate","None","Full frame graphic","Flat","Ball bounces as soft clicks","Diagrammatic minimalism","In-house animation; do NOT use the original study video (copyrighted)","n/a"),
("S023","Act II",305,340,"The forest at dusk; one tree lit, the rest falls dark: attention as a filter.","gen_still","Slow digital push and light change in edit","Wide","Dusk; single pool of light","Hum drops away; near silence","Chiaroscuro restraint","Two generated stills (lit / dark) cross-faded in edit","n/a"),
("S024","Act II",340,375,"Wason task on black: 2, 4, 6 appear; guesses appear and disappear; the rule appears last.","type","None","Centered numerals","Off-white on ink","Typewriter-soft keys","Puzzle clarity","None","n/a"),
("S025","Act II",375,420,"Timelapse: subway turnstiles or a busy intersection; eight million people as motion.","shoot","Locked-off timelapse","Wide","Day to night","City bed compressed","Urban scale","Tripod in public space without blocking passage","Midtown Manhattan"),
("S026","Act II",420,450,"Graphic: a door widens as more numbers count as a hit: 33, 3:33, 333, digit sums.","animate","None","Full frame graphic","Flat","Door creak, restrained","Diagrammatic minimalism","In-house animation","n/a"),
("S027","Act II",450,490,"An empty public basketball court; a ball bounces and settles. Type: Miller and Sanjurjo, 2018.","shoot","Locked-off","Wide","Morning","Ball bounces, echo","Quiet sports still life","Musashi alone; no players","Public court, any borough"),
("S028","Act II",490,510,"The forest; the ochre thread now visibly holds weight: a small stone hangs from it.","gen_video","Locked-off","Medium","Overcast","Thread creak","Sculptural tension","Runway clip 10 s, used at 20 s with slow motion","n/a"),
("S029","Act III",510,555,"Screen capture: the experiment script runs in a terminal; the seed is visible.","screen","None","Full screen, cropped","Screen","Key presses, then quiet","Method on screen","Musashi re-runs derivation_freedom.py himself and records","Home"),
("S030","Act III",555,580,"Chart: hit rate for 33 as reading rules are added, one ochre line per input type.","animate","None","Full frame chart","Flat","Soft tone per step","Data clarity","Chart from derivation_freedom_results.json","n/a"),
("S031","Act III",580,598,"Fifty small dots appear, one per number seen in a day; one turns ochre. Type: about 96 percent.","animate","None","Full frame","Flat","One soft tone","Data clarity","From results JSON","n/a"),
("S032","Act III",598,618,"Bars for 32, 33, 34 and 23 side by side; 33 is not the tallest.","animate","None","Full frame chart","Flat","Silence","Data clarity","From results JSON","n/a"),
("S033","Act III",618,660,"Screen capture of Musashi's own chat with a language model asking for a random number; type cards cite published findings.","screen","None","Cropped screen","Screen","Typing","Method on screen","Free-tier chat session recorded by Musashi; no paid API","Home"),
("S034","Act III",660,690,"A model's fluent answer about the meaning of 33 scrolls; threads grow out of the words.","gen_video","Slow scroll","Full frame composite","Screen glow","Hum returns","Text becoming image","Screen capture plus 10 s Runway overlay","Home"),
("S035","Coda",690,715,"Dawn at the river; Musashi in silhouette at a railing.","shoot","Locked-off","Wide","Blue hour","Water, distant traffic","Stillness","Tripod; self-timer","East River or Hudson waterfront"),
("S036","Coda",715,740,"The forest full of threads; one by one they vanish until one remains.","gen_still","Cross-dissolves between stills","Wide","Overcast","Hum thins","Subtraction","Series of generated stills (5), dissolved in edit","n/a"),
("S037","Coda",740,765,"The last thread goes slack and falls into snow.","gen_video","Locked-off","Medium","Overcast","Thread release, then nothing","Ending without spectacle","Runway clip 10 s, used at 25 s with slow motion","n/a"),
("S038","Coda",765,775,"Empty forest held in silence.","gen_still","Locked-off","Wide","Overcast","Silence 10 s","Negative space","Still from S037 end frame","n/a"),
("S039","Coda",775,780,"End mark: 33RD.","type","None","Centered","Off-white on ink","Low tone","Restraint","Licensed typeface","n/a"),
]
def tc(s): return f"{s//60}:{s%60:02d}"
def gen_plan(sid, method, dur):
    if method == "gen_video":
        used = min(dur, 10) if dur > 10 else dur  # long shots slowed from a 10 s clip
        return used * RATIO, TURBO
    if method == "gen_still":
        return 0, 0
    return 0, 0
STILL_CREDITS = {"S023": 2*4*8, "S036": 5*4*8, "S038": 0, "S012": 0}  # images x attempts x ~8 credits (ESTIMATE)
GEN4_SELECTS = {}  # Gen-4 re-render of selects is budgeted separately (B-004b) and only after PoC approval
def main():
    prev = 0; rows = []; tot_cred = 0
    for (sid,sc,a,b,desc,m,mv,fr,li,snd,ref,ast,loc) in S:
        if a != prev: sys.exit(f"gap/overlap before {sid}: {prev} vs {a}")
        prev = b; dur = b - a
        gs, cps = gen_plan(sid, m, dur)
        cred = gs*cps + STILL_CREDITS.get(sid,0) + GEN4_SELECTS.get(sid,0)*2*GEN4
        tot_cred += cred
        tool = "Runway" if m.startswith("gen") else ""
        model = {"gen_video":"Gen-4 Turbo (explore); Gen-4 (selects)" if sid in GEN4_SELECTS else "Gen-4 Turbo","gen_still":"Runway image model (TBD)"}.get(m,"")
        rows.append(dict(shot_id=sid,scene=sc,tc_in=tc(a),tc_out=tc(b),duration_s=dur,description=desc,source=m,camera_movement=mv,framing=fr,lighting=li,sound_design=snd,visual_reference=ref,assets_required=ast,gen_tool=tool,gen_model=model,gen_seconds_planned=gs,credits_per_s=cps,credits_est=cred,cost_usd_est=f"{cred*USD_PER_CREDIT:.2f}",location=loc,notes="PoC" if b<=40 else ""))
    if prev != 780: sys.exit(f"total {prev} != 780")
    out = os.path.join(EP,"06_shot_list","shot_list.csv")
    with open(out,"w",newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    poc = sum(r["credits_est"] for r in rows if r["notes"]=="PoC")
    by = {}
    for r in rows: by[r["source"]] = by.get(r["source"],0)+r["duration_s"]
    sb = ["# EP001 — The Weight of 33 · Storyboard", "", "Generated from `04_AUTOMATION/production/ep001_shots.py`. Edit the script, not this file.", "",
          "| Panel | Timecode | Frame | Movement | Light | Source | Visual reference (quality) |","|---|---|---|---|---|---|---|"]
    for r in rows: sb.append(f"| {r['shot_id']} | {r['tc_in']}–{r['tc_out']} | {r['description']} | {r['camera_movement']} | {r['lighting']} | {r['source']} | {r['visual_reference']} |")
    sb += ["", "## Screen time by image source (seconds)", ""] + [f"- {k}: {v}" for k,v in sorted(by.items())]
    open(os.path.join(EP,"05_storyboard","storyboard.md"),"w").write("\n".join(sb)+"\n")
    print(f"shots={len(rows)} runtime={tc(prev)} credits_total={tot_cred} usd_est={tot_cred*USD_PER_CREDIT:.2f} poc_credits={poc} by_source={by}")
if __name__ == "__main__": main()
