"""Fetch the corpus listed in corpus/manifest.json into data/raw/ and record sha256.

    python -m flow_a.download            # fetch missing files, verify, update manifest
    python -m flow_a.download --check    # only verify what is on disk

Documents marked manual_download (bot-protected sites) must be saved by hand
as data/raw/<id>.pdf; this script then verifies and hashes them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "corpus" / "manifest.json"
RAW = ROOT / "data" / "raw"


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for d in m["documents"]:
        f = RAW / f"{d['id']}.pdf"
        if not f.exists() and not args.check and not d.get("manual_download"):
            req = urllib.request.Request(d["url"], headers={"User-Agent": "Mozilla/5.0 (research corpus fetch)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                f.write_bytes(r.read())
        if not f.exists():
            print(f"MISSING  {d['id']}" + ("  (manual download: open the URL in a browser)" if d.get("manual_download") else ""))
            continue
        if f.read_bytes()[:4] != b"%PDF":
            print(f"NOT PDF  {d['id']}  (got an HTML page; download manually)")
            f.unlink()
            continue
        h = sha256(f)
        if d.get("sha256") and d["sha256"] != h:
            print(f"CHANGED  {d['id']}  bank replaced the file; keep the old hash in git history")
        d["sha256"], d["bytes"] = h, f.stat().st_size
        print(f"OK       {d['id']}  {f.stat().st_size:>9,d} bytes")
    MANIFEST.write_text(json.dumps(m, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
