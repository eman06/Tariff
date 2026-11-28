"""RQ1 census -> dashboard/data/census.json

    python -m flow_b.census
    python -m flow_b.census --meezan-check      # recall of our changes against Meezan's own old/new list

Of all gold V/C/A/S changes in the test pairs, how many are
  structural            not a plain cell edit (rows/columns added, removed, renamed, split, moved,
                        footnotes), or a cell edit whose impact includes S (period / unit / basis), or
  mis-attributed        the text diff (B2) has no note with exactly that (old row, new row) key:
                        it missed the change or reported it as removed + added / on another row.
share = |structural ∪ mis-attributed| / |V/C/A/S changes|, with a 95% Wilson interval.

The Meezan list (corpus id meezan_2027h1_changes) is only a recall check; it is never used as labels.
"""
from __future__ import annotations

import argparse
import json
import re

from rapidfuzz import fuzz

from flow_b.align import align_pair, load_pairs, pair_rows
from flow_b.changes import records
from flow_b.evalcommon import OWNER, ROOT, gold_changes, now, test_pairs, wilson, write
from flow_b.rows import load_doc, norm
from flow_b.textdiff import diff

PATTERNS = [
    ("period/unit change", lambda c: c["operation"] == "cell_edit" and "S" in [c["impact"], *c.get("secondary", [])]),
    ("new sub-row", lambda c: c["operation"] in ("row_add", "row_split")),
    ("removed row", lambda c: c["operation"] in ("row_remove", "row_merge")),
    ("renamed service", lambda c: c["operation"] == "row_rename"),
    ("column added", lambda c: c["operation"] in ("col_add", "col_split")),
    ("header scope", lambda c: c["operation"] in ("col_rename", "col_remove")),
    ("footnote moved", lambda c: c["operation"] in ("footnote_change", "row_move")),
]


def pattern(c: dict) -> str | None:
    return next((name for name, f in PATTERNS if f(c)), None)


def main_census() -> None:
    data = [(p, gold_changes(p["id"])) for p in test_pairs()]
    data = [(p, g) for p, g in data if g]
    if not data:
        print("no test-split gold changes yet -> census.json not written")
        return
    total = structural = misattr = either = 0
    by: dict[str, int] = {name: 0 for name, _ in PATTERNS}
    for p, g in data:
        text_keys = {(r.old_rid, r.new_rid) for r in (diff(p) or [])}
        for u in g["items"]:
            if u.get("sample") == "changed_rows":   # chosen because they changed: would bias prevalence
                continue
            for c in u["changes"]:
                if c["impact"] not in "VCAS":
                    continue
                total += 1
                pat = pattern(c)
                s = pat is not None
                m = (u["old"], u["new"]) not in text_keys
                structural += s
                misattr += m
                either += s or m
                if pat:
                    by[pat] += 1
    lo, hi = wilson(either, total)
    out = {"owner": OWNER, "updated": now(), "status": "complete" if len(data) >= 5 else "partial",
           "pairs": len(data), "vcas_changes": total, "structural": structural, "misattributed_by_text_diff": misattr,
           "share": round(either / total, 4) if total else 0.0, "ci95": [lo, hi],
           "by_pattern": [{"pattern": k, "count": v} for k, v in by.items()]}
    print(f"wrote {write('census', out)}  ({either}/{total} structural or mis-attributed)")


def meezan_check() -> None:
    """For each old->new line in Meezan's published change list, is there a structural record for it?"""
    lst = load_doc("meezan_2027h1_changes")
    pair = next(p for p in load_pairs() if p["id"] == "meezan_2026h2__2027h1")
    al = align_pair(pair, "hungarian")
    if lst is None or al is None:
        print("need canonical meezan_2027h1_changes, meezan_2026h2, meezan_2027h1")
        return
    recs = records(al, *pair_rows(pair))
    texts = [norm(" ".join(filter(None, [r.service, r.old_text, r.new_text]))) for r in recs]
    entries = []
    for t in lst.tables:
        grid: dict[int, dict[int, str]] = {}
        for c in t.cells:
            grid.setdefault(c.row, {})[c.col] = " ".join(c.text.split())
        for r in sorted(grid)[t.header_rows:]:
            line = " ".join(v for _, v in sorted(grid[r].items()) if v)
            if len(line) > 15 and re.search(r"\d", line):
                entries.append(line)
    found = []
    for e in entries:
        best = max((fuzz.token_set_ratio(norm(e), x) for x in texts), default=0)
        found.append({"entry": e[:200], "best_match": best, "found": best >= 70})
    k = sum(f["found"] for f in found)
    res = {"pair": pair["id"], "list_entries": len(entries), "found": k, "recall": round(k / len(entries), 4) if entries else None,
           "threshold": 70, "note": "string match of each published entry against structural records; a recall check, not labels",
           "entries": found}
    f = ROOT / "data" / "flow_b" / "meezan_check.json"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Meezan list: {k}/{len(entries)} entries found among structural records -> {f.relative_to(ROOT)}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--meezan-check", action="store_true")
    a = ap.parse_args()
    meezan_check() if a.meezan_check else main_census()
