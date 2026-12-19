#!/usr/bin/env python3
"""Sets up a LOCAL Ghost (http://localhost:2368) for previewing the 33RD theme.
Never point this at 33rd.ghost.io: it creates fixture content and changes settings.
Usage: python3 local_preview_setup.py <theme.zip> <routes.yaml>"""
import json, sys, uuid, urllib.request, http.cookiejar, os
BASE = os.environ.get("GHOST_LOCAL", "http://localhost:2368")
assert BASE.startswith("http://localhost") or BASE.startswith("http://127.0.0.1"), "local only"
API = BASE + "/ghost/api/admin"
jar = http.cookiejar.CookieJar()
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
H = {"Origin": BASE, "Accept-Version": "v6.0", "Content-Type": "application/json"}
EMAIL, PW = "preview@localhost.test", "local-preview-" + "33rd-only"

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

def multipart(path, field, filename, content, ctype):
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"{field}\"; filename=\"{filename}\"\r\nContent-Type: {ctype}\r\n\r\n").encode() + content + f"\r\n--{b}--\r\n".encode()
    h = {k: v for k, v in H.items() if k != "Content-Type"}; h["Content-Type"] = f"multipart/form-data; boundary={b}"
    return call("POST", path, raw=body, headers=h)

st = call("GET", "/authentication/setup/")
if not st["setup"][0]["status"]:
    call("POST", "/authentication/setup/", {"setup": [{"name": "Musashi Ide", "email": EMAIL, "password": PW, "blogTitle": "33RD"}]})
call("POST", "/session/", {"username": EMAIL, "password": PW})

theme_zip, routes = sys.argv[1], sys.argv[2]
multipart("/themes/upload/", "file", "thirtythird.zip", open(theme_zip, "rb").read(), "application/zip")
call("PUT", "/themes/thirtythird/activate/")
multipart("/settings/routes/yaml/", "routes", "routes.yaml", open(routes, "rb").read(), "text/yaml")

settings = {
    "title": "33RD", "description": "An Independent Label by Musashi Ide. New York.",
    "accent_color": "#8A1824", "cover_image": "", "members_signup_access": "all", "comments_enabled": "paid",
    "navigation": json.dumps([{"label": l, "url": u} for l, u in [("Journal", "/journal/"), ("Films", "/films/"), ("Society", "/society/"), ("Private", "/private/"), ("About", "/about/")]]),
    "secondary_navigation": json.dumps([{"label": l, "url": u} for l, u in [("Journal", "/journal/"), ("Films", "/films/"), ("The 33RD Society", "/society/"), ("Private Sessions", "/private/"), ("About", "/about/")]]),
}
call("PUT", "/settings/", {"settings": [{"key": k, "value": v} for k, v in settings.items()]})

fx = json.load(open(os.path.join(os.path.dirname(__file__), "preview_fixtures.json")))
tiers = call("GET", "/tiers/?filter=type:paid")["tiers"]
for t in fx["tiers"]:
    ex = [x for x in tiers if x["name"] == t["name"]]
    if ex: call("PUT", f"/tiers/{ex[0]['id']}/", {"tiers": [dict(t, id=ex[0]["id"])]})
    else:
        if tiers:  # Ghost ships one default paid tier; rename it instead of adding a second
            call("PUT", f"/tiers/{tiers[0]['id']}/", {"tiers": [dict(t, id=tiers[0]["id"])]}); tiers = []
        else: call("POST", "/tiers/", {"tiers": [t]})

existing = {p["slug"] for p in call("GET", "/posts/?limit=all&filter=status:[draft,published]")["posts"]}
existing |= {p["slug"] for p in call("GET", "/pages/?limit=all&filter=status:[draft,published]")["pages"]}
for p in call("GET", "/posts/?limit=all")["posts"]:
    if p["slug"] == "coming-soon": call("DELETE", f"/posts/{p['id']}/")
for kind in ("posts", "pages"):
    for item in fx[kind]:
        if item["slug"] in existing:  # fixtures always win locally (e.g. Ghost's default About page)
            cur = call("GET", f"/{kind}/slug/{item['slug']}/")[kind][0]
            call("PUT", f"/{kind}/{cur['id']}/?source=html", {kind: [dict(item, updated_at=cur["updated_at"])]})
        else:
            call("POST", f"/{kind}/?source=html", {kind: [item]})
print("local preview ready:", BASE)
