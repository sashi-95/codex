#!/usr/bin/env python3
"""Apply migration_map.json to the live 33RD Ghost site through the Admin API.

Dry run by default: it prints what would change. Pass --apply to write. Navigation is changed only with --nav (go-live step).
Safety rules built in:
- Every post or page update sends the updated_at it read, so Ghost refuses the write if the founder edited
  the item since then (409). Such items are skipped and reported, never overwritten.
- Only the fields in the map are sent. Bodies are untouched except the approved membership corrections, and those
  are applied only if the exact "before" text is still present.
- No status changes: drafts stay drafts, nothing is published, no email is sent, private mode is not touched,
  Stripe is not touched. The theme is not activated here.
Key: GHOST_ADMIN_API_KEY in the environment or 33RD-STUDIO/.env. Take a backup first (live_audit.py)."""
import json, os, pathlib, sys, urllib.error, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from deploy_theme import token
from live_audit import load_env

APPLY = "--apply" in sys.argv
HERE = pathlib.Path(__file__).parent
log = []

def call(method, path, body=None, query=""):
    url = API + path + query
    if method != "GET" and not APPLY:
        log.append(f"DRY  {method} {path}{query} {json.dumps(body, ensure_ascii=False)[:300]}")
        return None
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={
        "Authorization": f"Ghost {token(KEY)}", "Accept-Version": "v5.0", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            out = json.loads(r.read().decode() or "{}")
            if method != "GET": log.append(f"OK   {method} {path}")
            return out
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:400]
        log.append(f"FAIL {method} {path} -> {e.code} {msg}")
        return None

def main():
    global API, KEY
    load_env()
    KEY = os.environ["GHOST_ADMIN_API_KEY"]
    API = os.environ.get("GHOST_URL", "https://33rd.ghost.io").rstrip("/") + "/ghost/api/admin"
    m = json.load(open(HERE / "migration_map.json"))

    s = m["site_settings"]
    settings = [{"key": "description", "value": s["description"]}, {"key": "accent_color", "value": s["accent_color"]}]
    if "--nav" in sys.argv:  # only together with publishing the pages it links to (go-live step)
        settings += [{"key": "navigation", "value": json.dumps([{"label": l, "url": u} for l, u in s["navigation"]])},
                     {"key": "secondary_navigation", "value": json.dumps([{"label": l, "url": u} for l, u in s["secondary_navigation"]])}]
    call("PUT", "/settings/", {"settings": settings})

    tags = {t["slug"]: t for t in call("GET", "/tags/", query="?limit=all")["tags"]}
    for t in m["tags"]:
        if t["slug"] in tags:
            cur = tags[t["slug"]]
            if (cur.get("description") or "") != t["description"]:
                call("PUT", f"/tags/{cur['id']}/", {"tags": [{"description": t["description"], "updated_at": cur["updated_at"]}]})
        else:
            call("POST", "/tags/", {"tags": [t]})

    for kind in ("posts", "pages"):
        items = {p["slug"]: p for p in call("GET", f"/{kind}/", query="?limit=all&formats=html&include=tags&filter=status:[draft,published,scheduled]")[kind]}
        for slug in set(m[kind]) | set(m["page_corrections"] if kind == "pages" else []):
            if slug not in items:
                log.append(f"SKIP {kind}/{slug}: not on the live site"); continue
            cur, want = items[slug], m[kind].get(slug, {})
            body = {"updated_at": cur["updated_at"]}
            if "custom_excerpt" in want and cur.get("custom_excerpt") != want["custom_excerpt"]:
                body["custom_excerpt"] = want["custom_excerpt"]
            if "featured" in want and cur.get("featured") != want["featured"]:
                body["featured"] = want["featured"]
            if "tags" in want:
                names = [t["name"] for t in cur.get("tags", [])]
                merged = want["tags"] + [n for n in names if n not in want["tags"]]
                if merged != names: body["tags"] = [{"name": n} for n in merged]
            query = ""
            fixes = m["page_corrections"].get(slug) if kind == "pages" else None
            if fixes:
                html = cur["html"]
                for f in fixes:
                    if html.count(f["before"]) != 1:
                        log.append(f"SKIP correction in {slug}: original text changed on the live site"); html = None; break
                    html = html.replace(f["before"], f["after"])
                if html: body["html"] = html; query = "?source=html"
            if len(body) > 1:
                call("PUT", f"/{kind}/{cur['id']}/", {kind: [body]}, query)

    tiers = call("GET", "/tiers/", query="?limit=all")["tiers"]
    free = [t for t in tiers if t["type"] == "free"][0]
    call("PUT", f"/tiers/{free['id']}/", {"tiers": [dict(free, **m["tiers"]["free"])]})
    paid = [t for t in tiers if t["type"] == "paid" and t.get("active")]
    by_name = {t["name"]: t for t in paid}
    for i, want in enumerate(m["tiers"]["paid"]):
        target = by_name.get(want["name"]) or (paid[0] if i == 0 and paid and paid[0]["name"] not in [w["name"] for w in m["tiers"]["paid"]] else None)
        if target:
            call("PUT", f"/tiers/{target['id']}/", {"tiers": [dict(target, visibility="public", **want)]})
        else:
            call("POST", "/tiers/", {"tiers": [dict(want, visibility="public")]})

    print("\n".join(log) or "nothing to change")
    print("mode:", "APPLY" if APPLY else "dry run")

if __name__ == "__main__":
    main()
