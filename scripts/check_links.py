#!/usr/bin/env python3
"""Verify every link in README.md is alive.

Usage:
    python scripts/check_links.py            # check README.md links

GitHub repos are checked via the GitHub API (stars/license/language);
Hugging Face models/datasets via the HF API; everything else via HTTP HEAD
(falling back to GET). Exits non-zero if any link is dead.
"""
import json, os, re, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = {"User-Agent": "awesome-persian-ai-linkcheck/1.0"}
if os.environ.get("GITHUB_TOKEN"):
    UA["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]

def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return r.status, r.read() if method == "GET" else b""
    except urllib.error.HTTPError as e:
        return e.code, b""
    except Exception:
        return 0, b""

def check(url):
    """Return (ok, meta dict)."""
    m = re.match(r"https://github\.com/([^/]+)/([^/#?]+)/?$", url)
    if m:
        status, body = fetch(f"https://api.github.com/repos/{m.group(1)}/{m.group(2)}")
        if status == 200:
            d = json.loads(body)
            return True, {"stars": d.get("stargazers_count"),
                          "license": (d.get("license") or {}).get("spdx_id"),
                          "language": d.get("language"),
                          "archived": d.get("archived")}
        if status in (403, 429):  # API rate limit: fall back to page HEAD
            s2, _ = fetch(url, "HEAD")
            return 200 <= s2 < 400, {"status": s2, "note": "api-rate-limited"}
        return False, {"status": status}
    m = re.match(r"https://huggingface\.co/(datasets/)?([^/]+/[^/#?]+)/?$", url)
    if m and m.group(2).split("/")[0] not in ("spaces", "collections"):
        kind = "datasets" if m.group(1) else "models"
        status, body = fetch(f"https://huggingface.co/api/{kind}/{m.group(2)}")
        if status == 200:
            d = json.loads(body)
            return True, {"downloads": d.get("downloads"), "likes": d.get("likes")}
        if status in (401, 403):  # gated model: page existence is enough
            s2, _ = fetch(url, "HEAD")
            return 200 <= s2 < 400, {"status": s2, "note": "gated"}
        return False, {"status": status}
    status, _ = fetch(url, "HEAD")
    if status in (403, 405, 0):
        status, _ = fetch(url, "GET")
    return 200 <= status < 400, {"status": status}

def main():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    urls = sorted(set(re.findall(r"\]\((https?://[^)\s]+)\)", text)))
    urls = [u for u in urls if "shields.io" not in u and "badge" not in u]
    dead = []
    for u in urls:
        ok, meta = check(u)
        print(("OK  " if ok else "DEAD"), u, meta, flush=True)
        if not ok:
            dead.append(u)
    print(f"\n{len(urls)-len(dead)}/{len(urls)} alive")
    return 1 if dead else 0

if __name__ == "__main__":
    sys.exit(main())
