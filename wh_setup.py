#!/usr/bin/env python3
import json, subprocess, sys, urllib.request

def req(url, method="GET", data=None, headers=None):
    r = urllib.request.Request(url, method=method,
                               data=json.dumps(data).encode() if data else None,
                               headers={"Content-Type": "application/json", **(headers or {})})
    with urllib.request.urlopen(r, timeout=30) as resp:
        return json.loads(resp.read().decode())

d1 = req("https://webhook.site/token", "POST", {})
d2 = req("https://webhook.site/token", "POST", {})
u1, u2 = d1["uuid"], d2["uuid"]
print("D1", u1, "D2", u2)

disc = {"issuer": f"https://webhook.site/{u1}", "jwks_uri": f"https://webhook.site/{u2}/jwks.json"}
jwks = open("/tmp/fakeidp/jwks.json").read()

req(f"https://webhook.site/token/{u1}", "PATCH",
    {"response": {"status": 200, "content": json.dumps(disc), "content_type": "application/json"}})
req(f"https://webhook.site/token/{u2}", "PATCH",
    {"response": {"status": 200, "content": jwks, "content_type": "application/json"}})

print("discovery:", json.dumps(disc))
open("/tmp/fakeidp/iss.txt", "w").write(f"https://webhook.site/{u1}")
