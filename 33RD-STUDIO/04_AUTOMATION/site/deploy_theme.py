#!/usr/bin/env python3
"""Upload (and optionally activate) the 33RD theme through the Ghost Admin API.

Run on your own computer, never commit the key:
  export GHOST_URL=https://33rd.ghost.io
  export GHOST_ADMIN_API_KEY=<id>:<secret>   # Ghost Admin > Settings > Integrations > custom integration
  python3 deploy_theme.py ../../releases/thirtythird-0.1.0.zip            # upload only
  python3 deploy_theme.py ../../releases/thirtythird-0.1.0.zip --activate # upload and switch theme
Uploading does not change the live site. Activation does; back up first (docs/operations/backup_procedure.md).
Standard library only. JWT (HS256) is signed per request with a 5-minute expiry, as Ghost requires."""
import base64, hashlib, hmac, json, os, sys, time, uuid, urllib.request

def b64(b): return base64.urlsafe_b64encode(b).rstrip(b"=").decode()

def token(key):
    kid, secret = key.split(":")
    header = {"alg": "HS256", "typ": "JWT", "kid": kid}
    now = int(time.time())
    payload = {"iat": now, "exp": now + 300, "aud": "/admin/"}
    msg = f"{b64(json.dumps(header).encode())}.{b64(json.dumps(payload).encode())}"
    sig = hmac.new(bytes.fromhex(secret), msg.encode(), hashlib.sha256).digest()
    return f"{msg}.{b64(sig)}"

def req(method, url, key, data=None, ctype=None):
    h = {"Authorization": f"Ghost {token(key)}", "Accept-Version": "v5.0"}
    if ctype: h["Content-Type"] = ctype
    r = urllib.request.Request(url, data=data, method=method, headers=h)
    with urllib.request.urlopen(r) as resp:
        return json.loads(resp.read().decode() or "{}")

def main():
    if len(sys.argv) < 2: sys.exit(__doc__)
    base = os.environ["GHOST_URL"].rstrip("/"); key = os.environ["GHOST_ADMIN_API_KEY"]
    api = base + "/ghost/api/admin"
    zpath = sys.argv[1]; activate = "--activate" in sys.argv
    # Integration tokens may not list themes (Ghost returns 403), so the current theme name
    # must be noted by hand in Ghost Admin > Settings > Design before activating.
    b = uuid.uuid4().hex
    body = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{os.path.basename(zpath)}\"\r\nContent-Type: application/zip\r\n\r\n").encode() + open(zpath, "rb").read() + f"\r\n--{b}--\r\n".encode()
    up = req("POST", api + "/themes/upload/", key, body, f"multipart/form-data; boundary={b}")["themes"][0]
    print("uploaded:", up["name"], "warnings:", len(up.get("warnings", []) or []), "errors:", len(up.get("errors", []) or []))
    if activate:
        t = req("PUT", f"{api}/themes/{up['name']}/activate/", key)["themes"][0]
        print("activated:", t["name"], "active:", t.get("active"))
        print("roll back: Ghost Admin > Settings > Design > Change theme > activate the previous theme")

if __name__ == "__main__":
    main()
