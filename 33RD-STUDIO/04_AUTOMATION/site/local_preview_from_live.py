#!/usr/bin/env python3
"""Rebuild the LOCAL Ghost preview (http://localhost:2368) from a live backup plus migration_map.json.

Local only: it deletes every local post and page, then imports the founder's live drafts (published locally
so they render), applies the homepage copy mapping, tags, tiers and the approved membership corrections.
Never point it at 33rd.ghost.io.

  python3 local_preview_from_live.py <theme.zip> <routes.yaml> <backups/live-...> [--as-live]
--as-live reproduces the live state instead (statuses as on the live site, no skipped items, theme 'source',
private mode on, routes not changed) so go_live_private.py can be rehearsed locally."""
import json, os, sys, uuid, urllib.error, urllib.request, http.cookiejar

BASE = os.environ.get("GHOST_LOCAL", "http://localhost:2368")
assert BASE.startswith(("http://localhost", "http://127.0.0.1")), "local only"
API = BASE + "/ghost/api/admin"
H = {"Origin": BASE, "Accept-Version": "v6.0", "Content-Type": "application/json"}
EMAIL, PW = "preview@localhost.test", "local-preview-" + "33rd-only"
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
HERE = os.path.dirname(os.path.abspath(__file__))

def call(method, path, body=None, raw=None, headers=None):
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    req = urllib.request.Request(API + path, data=data, method=method, headers=headers or H)
    try:
        with op.open(req) as r:
            t = r.read().decode()
            try: return json.loads(t) if t else {}
            except ValueError: return {"text": t}
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{method} {path} -> {e.code}: {e.read().decode()[:600]}")

def upload(path, field, filename, content, ctype):
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"{field}\"; filename=\"{filename}\"\r\n"
            f"Content-Type: {ctype}\r\n\r\n").encode() + content + f"\r\n--{b}--\r\n".encode()
    h = dict(H); h["Content-Type"] = f"multipart/form-data; boundary={b}"
    return call("POST", path, raw=body, headers=h)

def main():
    theme_zip, routes, backup = sys.argv[1:4]
    as_live = "--as-live" in sys.argv
    m = json.load(open(os.path.join(HERE, "migration_map.json")))
    if not call("GET", "/authentication/setup/")["setup"][0]["status"]:
        call("POST", "/authentication/setup/", {"setup": [{"name": "Musashi Ide", "email": EMAIL, "password": PW, "blogTitle": "33RD"}]})
    call("POST", "/session/", {"username": EMAIL, "password": PW})

    upload("/themes/upload/", "file", "thirtythird.zip", open(theme_zip, "rb").read(), "application/zip")
    call("PUT", "/themes/thirtythird/activate/")
    if as_live:
        live_routes = os.path.join(HERE, "../../06_ARCHIVE/live-routes-20261213/routes.yaml")
        upload("/settings/routes/yaml/", "routes", "routes.yaml", open(live_routes, "rb").read(), "text/yaml")
    else:
        upload("/settings/routes/yaml/", "routes", "routes.yaml", open(routes, "rb").read(), "text/yaml")

    s = m["site_settings"]
    settings = {"title": "33RD", "description": s["description"], "accent_color": s["accent_color"], "cover_image": "",
                "members_signup_access": "all", "comments_enabled": "paid",
                "navigation": json.dumps([{"label": l, "url": u} for l, u in s["navigation"]]),
                "secondary_navigation": json.dumps([{"label": l, "url": u} for l, u in s["secondary_navigation"]])}
    call("PUT", "/settings/", {"settings": [{"key": k, "value": v} for k, v in settings.items()]})
    call("PUT", "/custom_theme_settings/", {"custom_theme_settings": [{"key": k, "value": v} for k, v in m["theme_settings"].items()]})

    for kind in ("posts", "pages"):
        for p in call("GET", f"/{kind}/?limit=all&filter=status:[draft,published,scheduled]")[kind]:
            call("DELETE", f"/{kind}/{p['id']}/")
    have = {t["slug"]: t for t in call("GET", "/tags/?limit=all")["tags"]}
    for t in m["tags"]:
        if t["slug"] in have:
            call("PUT", f"/tags/{have[t['slug']]['id']}/", {"tags": [dict(t, updated_at=have[t["slug"]]["updated_at"])]})
        else:
            call("POST", "/tags/", {"tags": [t]})

    tiers = call("GET", "/tiers/?limit=all")["tiers"]
    free = [t for t in tiers if t["type"] == "free"][0]
    call("PUT", f"/tiers/{free['id']}/", {"tiers": [dict(free, **m["tiers"]["free"])]})
    paid = [t for t in tiers if t["type"] == "paid"]
    for i, want in enumerate(m["tiers"]["paid"]):
        if i < len(paid):
            call("PUT", f"/tiers/{paid[i]['id']}/", {"tiers": [dict(paid[i], active=True, visibility="public", **want)]})
        else:
            call("POST", "/tiers/", {"tiers": [dict(want, visibility="public")]})
    for extra in paid[len(m["tiers"]["paid"]):]:
        call("PUT", f"/tiers/{extra['id']}/", {"tiers": [dict(extra, active=False)]})

    for kind in ("posts", "pages"):
        for p in json.load(open(os.path.join(backup, f"{kind}.json")))[kind]:
            if p["slug"] in m["skip_in_preview"] and not as_live:
                continue
            extra = m[kind].get(p["slug"], {})
            item = {"title": p["title"], "slug": p["slug"], "status": p["status"] if as_live else "published", "visibility": p.get("visibility", "public"),
                    "featured": extra.get("featured", False), "custom_excerpt": extra.get("custom_excerpt"),
                    "tags": [{"name": n} for n in extra.get("tags", [])]}
            fixes = m["page_corrections"].get(p["slug"])
            if fixes:
                html = p["html"]
                for f in fixes:
                    if f["after"] in html:  # already applied on the live site
                        continue
                    assert html.count(f["before"]) == 1, f"correction text not found in {p['slug']}"
                    html = html.replace(f["before"], f["after"])
                item["html"] = html
                call("POST", f"/{kind}/?source=html", {kind: [item]})
            else:
                item["lexical"] = p["lexical"]
                call("POST", f"/{kind}/", {kind: [item]})
    if as_live:
        call("PUT", "/themes/source/activate/")
        call("PUT", "/settings/", {"settings": [{"key": "is_private", "value": True}, {"key": "password", "value": "local-preview"}]})
    print("local preview rebuilt from", backup, "(as live)" if as_live else "")

if __name__ == "__main__":
    main()
