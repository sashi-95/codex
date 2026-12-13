#!/usr/bin/env python3
"""Switch 33rd.ghost.io to theme thirtythird while the site stays PRIVATE (password). Dry run by default.

  python3 go_live_private.py             # print the plan and check preconditions
  python3 go_live_private.py --apply     # do it (needs founder approval 33-A-004)
  python3 go_live_private.py --rollback  # back to the state before --apply (uses the newest backup taken by --apply)

--apply order:
  1. preconditions: private mode on, Stripe off, active theme recorded; fresh backup (live_audit.py)
  2. check that theme/routes.yaml is already uploaded (integration tokens get 403 on routes upload, so the founder
     uploads it in Admin; the live default is kept in 06_ARCHIVE/live-routes-20261213/routes.yaml)
  3. publish the pages and posts in PUBLISH (no newsletter parameter, so no email is sent);
     move 'about' (Ghost default text) and '33rd' (the hand-built homepage, kept as backup) to draft
  4. free tier welcome page -> /welcome/
  5. activate the theme
Never touched: private mode, Stripe, newsletters, members. Navigation, description, accent colour and cover image need
a staff login (integration tokens get 403 on /settings/); see docs/operations/go_live_runbook.md."""
import json, os, pathlib, subprocess, sys, urllib.error, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from deploy_theme import token
from live_audit import load_env

ROOT = pathlib.Path(__file__).resolve().parents[2]
THEME = "thirtythird-0.2.2"
PUBLISH = {"pages": ["musashi-ide", "the-33rd-society", "collaborations", "private-sessions", "welcome"],
           "posts": ["the-weight-of-33", "the-friday-promise", "the-red-thread", "the-ai-gave-the-right-answer-the-user-was-still-stuck"]}
TO_DRAFT = {"pages": ["about", "33rd"], "posts": []}
MODE = "apply" if "--apply" in sys.argv else "rollback" if "--rollback" in sys.argv else "dry"

def req(method, path, body=None, raw=None, ctype="application/json"):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    r = urllib.request.Request(API + path, data=data, method=method, headers={
        "Authorization": f"Ghost {token(KEY)}", "Accept-Version": "v5.0", "Content-Type": ctype})
    with urllib.request.urlopen(r, timeout=120) as resp:
        t = resp.read().decode()
        return json.loads(t) if t.strip().startswith("{") else t

def write(method, path, body=None, **kw):
    if MODE == "dry":
        print("DRY ", method, path, json.dumps(body, ensure_ascii=False)[:160] if body else "")
        return None
    out = req(method, path, body, **kw); print("OK  ", method, path); return out

def routes_match(path):
    norm = lambda s: [l.rstrip() for l in s.splitlines() if l.strip() and not l.lstrip().startswith("#")]
    return norm(req("GET", "/settings/routes/yaml/")) == norm(path.read_text())

def set_status(plan):
    for kind, slugs in plan.items():
        items = {p["slug"]: p for p in req("GET", f"/{kind}/?limit=all&filter=status:[draft,published]")[kind]}
        for slug, status in slugs:
            cur = items.get(slug)
            if not cur: print("SKIP", kind, slug, "(not found)"); continue
            if cur["status"] == status: continue
            write("PUT", f"/{kind}/{cur['id']}/", {kind: [{"status": status, "updated_at": cur["updated_at"]}]})

def main():
    global API, KEY
    load_env()
    KEY = os.environ["GHOST_ADMIN_API_KEY"]
    API = os.environ.get("GHOST_URL", "https://33rd.ghost.io").rstrip("/") + "/ghost/api/admin"
    s = {x["key"]: x["value"] for x in req("GET", "/settings/")["settings"]}
    print("now: theme", s["active_theme"], "| private", s["is_private"], "| paid members", s["paid_members_enabled"])
    if not s["is_private"]:
        sys.exit("STOP: the site is public. This script only runs on a private site.")

    if MODE == "rollback":
        last = json.loads((ROOT / "backups" / "go_live_state.json").read_text())
        print("FOUNDER: upload 06_ARCHIVE/live-routes-20261213/routes.yaml in Admin (Settings > Labs > Routes)")
        set_status({k: [(slug, st) for slug, st in v.items()] for k, v in last["status"].items()})
        free = [t for t in req("GET", "/tiers/?limit=all")["tiers"] if t["type"] == "free"][0]
        write("PUT", f"/tiers/{free['id']}/", {"tiers": [dict(free, welcome_page_url=last["welcome_page_url"])]})
        write("PUT", f"/themes/{last['theme']}/activate/")
        return

    if s["paid_members_enabled"]:
        sys.exit("STOP: Stripe is connected. Re-check the plan with the founder first.")
    if MODE == "apply":
        subprocess.run([sys.executable, str(pathlib.Path(__file__).with_name("live_audit.py"))], check=True, stdout=subprocess.DEVNULL)
    state = {"theme": s["active_theme"], "status": {}, "welcome_page_url": None}
    for kind in ("posts", "pages"):
        items = {p["slug"]: p["status"] for p in req("GET", f"/{kind}/?limit=all&filter=status:[draft,published]")[kind]}
        state["status"][kind] = {slug: items[slug] for slug in PUBLISH[kind] + TO_DRAFT[kind] if slug in items}
    free = [t for t in req("GET", "/tiers/?limit=all")["tiers"] if t["type"] == "free"][0]
    state["welcome_page_url"] = free.get("welcome_page_url")
    if MODE == "apply":
        (ROOT / "backups" / "go_live_state.json").write_text(json.dumps(state, indent=2))

    if not routes_match(ROOT / "theme" / "routes.yaml"):
        msg = "theme/routes.yaml is not uploaded yet (founder: Admin > Settings > Labs > Routes)."
        if MODE == "apply": sys.exit("STOP: " + msg)
        print("TODO", msg)
    set_status({k: [(x, "published") for x in PUBLISH[k]] + [(x, "draft") for x in TO_DRAFT[k]] for k in PUBLISH})
    write("PUT", f"/tiers/{free['id']}/", {"tiers": [dict(free, welcome_page_url="/welcome/")]})
    write("PUT", f"/themes/{THEME}/activate/")
    print("mode:", MODE, "| saved state for rollback:", MODE == "apply")

if __name__ == "__main__":
    main()
