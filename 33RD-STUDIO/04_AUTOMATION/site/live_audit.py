#!/usr/bin/env python3
"""Read-only audit and JSON backup of the live 33RD Ghost site through the Admin API.

Nothing is written to Ghost. Output goes to 33RD-STUDIO/backups/live-<UTC timestamp>/ (git-ignored).
Member personal data is never saved: only the member count is recorded.

Key: GHOST_ADMIN_API_KEY=<id>:<secret> in the environment or in 33RD-STUDIO/.env (git-ignored).
URL: GHOST_URL (default https://33rd.ghost.io).
  python3 live_audit.py
Each endpoint is tried separately; one that the integration may not read (Ghost answers 403) is
reported as such, not treated as a failure of the whole audit."""
import json, os, pathlib, sys, time, urllib.error, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from deploy_theme import token  # same HS256 per-request JWT

ROOT = pathlib.Path(__file__).resolve().parents[2]

def load_env():
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text().splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def get(api, path, key):
    r = urllib.request.Request(api + path, headers={"Authorization": f"Ghost {token(key)}", "Accept-Version": "v5.0"})
    try:
        with urllib.request.urlopen(r, timeout=60) as resp:
            return resp.status, resp.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()

def main():
    load_env()
    key = os.environ.get("GHOST_ADMIN_API_KEY")
    if not key or ":" not in key:
        sys.exit("GHOST_ADMIN_API_KEY (<id>:<secret>) is not set")
    api = os.environ.get("GHOST_URL", "https://33rd.ghost.io").rstrip("/") + "/ghost/api/admin"
    out = ROOT / "backups" / time.strftime("live-%Y%m%dT%H%M%SZ", time.gmtime())
    out.mkdir(parents=True)
    content = "&formats=html,lexical&include=tags,authors,tiers&limit=all&filter=status:[draft,published,scheduled,sent]"
    endpoints = {
        "site": "/site/",
        "settings": "/settings/",
        "posts": "/posts/?" + content.lstrip("&"),
        "pages": "/pages/?" + content.lstrip("&"),
        "tags": "/tags/?limit=all&include=count.posts",
        "tiers": "/tiers/?limit=all&include=monthly_price,yearly_price,benefits",
        "newsletters": "/newsletters/?limit=all",
        "offers": "/offers/?limit=all",
        "themes": "/themes/",
        "db_export": "/db/",
    }
    report = {}
    for name, path in endpoints.items():
        status, body = get(api, path, key)
        if status == 200:
            (out / f"{name}.json").write_bytes(body)
        report[name] = status
    status, body = get(api, "/members/?limit=1&fields=id", key)
    report["members"] = status
    if status == 200:
        report["member_count"] = json.loads(body)["meta"]["pagination"]["total"]
    summary = {"endpoints": report}
    for kind in ("posts", "pages"):
        f = out / f"{kind}.json"
        if f.exists():
            summary[kind] = [{"id": p["id"], "title": p["title"], "slug": p["slug"], "status": p["status"],
                              "visibility": p.get("visibility"), "updated_at": p["updated_at"],
                              "tags": [t["name"] for t in p.get("tags", [])]}
                             for p in json.loads(f.read_text())[kind]]
    (out / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print(json.dumps(summary, indent=2, ensure_ascii=False))
    print("saved:", out)

if __name__ == "__main__":
    main()
