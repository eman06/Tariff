"""Shared helpers for the Flow B evaluation scripts (gold loading, P/R/F1, Wilson interval)."""
from __future__ import annotations

import json
import math
from datetime import datetime, timezone
from pathlib import Path

from flow_b.align import load_pairs

ROOT = Path(__file__).resolve().parents[1]
DASH = ROOT / "dashboard" / "data"
GOLD = Path(__file__).resolve().parent / "gold"
OWNER = "Ali Mazhar (23i-0796)"


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def test_pairs() -> list[dict]:
    return [p for p in load_pairs() if p["split"] == "test"]


def gold_alignment(pid: str) -> dict | None:
    f = GOLD / "alignments" / f"{pid}.json"
    if not f.exists():
        return None
    g = json.loads(f.read_text(encoding="utf-8"))
    g["items"] = [it for it in g["items"] if it["label"] and not it["unsure"]]
    return g if g["items"] else None


def gold_changes(pid: str) -> dict | None:
    f = GOLD / "changes" / f"{pid}.json"
    if not f.exists():
        return None
    g = json.loads(f.read_text(encoding="utf-8"))
    g["items"] = [u for u in g["items"] if u["changes"] is not None]
    return g if g["items"] else None


def gold_links(items: list[dict]) -> tuple[set, set, set]:
    """Gold row links (old, new) incl. (old, None) / (None, new), plus the old and new ids covered."""
    links, olds, news = set(), set(), set()
    for it in items:
        (olds if it["side"] == "old" else news).add(it["id"])
        if it["label"] in ("removed", "added") or not it["partners"]:
            links.add((it["id"], None) if it["side"] == "old" else (None, it["id"]))
        else:
            for p in it["partners"]:
                links.add((it["id"], p) if it["side"] == "old" else (p, it["id"]))
    return links, olds, news


def pred_links(rows: list[dict], olds: set, news: set) -> set:
    """Predicted row links restricted to rows that are in the gold sample."""
    return {(l["old"], l["new"]) for l in rows if l["old"] in olds or l["new"] in news}


def prf(tp: int, n_pred: int, n_gold: int) -> tuple[float, float, float]:
    p = tp / n_pred if n_pred else 0.0
    r = tp / n_gold if n_gold else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return round(p, 4), round(r, 4), round(f, 4)


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(max(0.0, c - h), 4), round(min(1.0, c + h), 4))


def write(name: str, obj: dict) -> Path:
    DASH.mkdir(parents=True, exist_ok=True)
    f = DASH / f"{name}.json"
    f.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")
    return f
