"""Gold labelling for Flow B. Read flow_b/gold/GUIDELINES.md first.

    python -m flow_b.gold.tool sample  --pair meezan_2025h2__2026h1 --n-old 40 --n-new 20
    python -m flow_b.gold.tool label   --pair meezan_2025h2__2026h1 [--who Ali]      # alignment labels
    python -m flow_b.gold.tool changes --pair meezan_2025h2__2026h1 [--who Ali]      # change labels
    python -m flow_b.gold.tool second  --pair meezan_2025h2__2026h1                  # 20% copy for a 2nd labeller
    python -m flow_b.gold.tool label   --pair ... --second --who Umaima              # 2nd labeller works on the copy
    python -m flow_b.gold.tool kappa
    python -m flow_b.gold.tool status

Candidates are the 6 most similar rows by plain string similarity over the whole other document,
shown in random order; the aligner's prediction is never shown.
"""
from __future__ import annotations

import argparse
import json
import random
from datetime import date
from pathlib import Path

from rapidfuzz import fuzz

from flow_b.align import load_pairs, pair_rows, parser_of
from flow_b.rows import Row, norm

GOLD = Path(__file__).resolve().parent
ALIGN_DIR = GOLD / "alignments"
CHANGE_DIR = GOLD / "changes"
ALIGN_LABELS = {"m": "matched", "r": "removed", "a": "added", "s": "split", "g": "merged"}
OPS = ["cell_edit", "row_add", "row_remove", "row_rename", "row_move", "row_split", "row_merge",
       "col_add", "col_remove", "col_rename", "col_split", "footnote_change",
       "header_change", "table_add", "table_remove"]


def _pair(pid: str) -> dict:
    p = next((p for p in load_pairs() if p["id"] == pid), None)
    if p is None:
        raise SystemExit(f"unknown pair {pid}")
    return p


def _f(pid: str, kind: str, second: bool = False) -> Path:
    d = ALIGN_DIR if kind == "align" else CHANGE_DIR
    return d / f"{pid}{'.second' if second else ''}.json"


def _load(f: Path) -> dict:
    return json.loads(f.read_text(encoding="utf-8"))


def _save(f: Path, obj: dict) -> None:
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(json.dumps(obj, indent=1, ensure_ascii=False), encoding="utf-8")


def _brief(r: Row) -> dict:
    return {"id": r.rid, "page": r.page, "text": r.text()[:600]}


# ------------------------------------------------------------------ sample
def cmd_sample(a) -> None:
    p = _pair(a.pair)
    f = _f(p["id"], "align")
    if f.exists() and not a.force:
        raise SystemExit(f"{f} exists (use --force to resample; this discards labels)")
    old, new = pair_rows(p)
    if not old or not new:
        raise SystemExit("canonical tables missing; run flow_a.run_extraction first")
    rng = random.Random(a.seed)
    items = []
    for side, src, dst, n in (("old", old, new, a.n_old), ("new", new, old, a.n_new)):
        ids = sorted(src)
        for rid in rng.sample(ids, min(n, len(ids))):
            r = src[rid]
            key = norm(r.text())
            cands = sorted(dst.values(), key=lambda x: -fuzz.token_set_ratio(key, norm(x.text())))[:6]
            rng.shuffle(cands)
            items.append({"side": side, "id": rid, "page": r.page, "text": r.text()[:600],
                          "candidates": [_brief(c) for c in cands],
                          "label": None, "partners": [], "unsure": False, "bad_extraction": False, "comment": ""})
    _save(f, {"pair": p["id"], "split": p["split"], "old_doc": p["old"], "new_doc": p["new"], "parser": parser_of(p), "labeller": None,
              "guideline": "flow_b/gold/GUIDELINES.md", "seed": a.seed, "created": date.today().isoformat(), "items": items})
    print(f"wrote {f} with {len(items)} items")


# ------------------------------------------------------------------ interactive alignment labelling
def _ask(prompt: str) -> str:
    try:
        return input(prompt).strip()
    except EOFError:
        return "q"


def cmd_label(a) -> None:
    f = _f(a.pair, "align", a.second)
    g = _load(f)
    g["labeller"] = g.get("labeller") or a.who
    todo = [it for it in g["items"] if it["label"] is None and not it["unsure"]]
    print(f"{len(todo)} of {len(g['items'])} items left. Keys: 1-6 candidate(s) e.g. '2' or '2,5' | m <id> | "
          f"r removed | a added | s 1,3 split | g 2 merged | u unsure | b toggle bad extraction | q quit")
    for it in todo:
        other = "new" if it["side"] == "old" else "old"
        print("\n" + "=" * 100 + f"\n{it['side'].upper()} p{it['page']}  {it['id']}\n  {it['text']}\n-- candidates in {other} version:")
        for k, c in enumerate(it["candidates"], 1):
            print(f"  {k}. p{c['page']} {c['id']}\n     {c['text'][:300]}")
        while True:
            x = _ask("> ")
            if x == "q":
                _save(f, g)
                return
            if x == "b":
                it["bad_extraction"] = not it["bad_extraction"]
                print(f"bad_extraction={it['bad_extraction']}")
                continue
            if x == "u":
                it["unsure"] = True
                break
            if x in ("r", "a"):
                it["label"], it["partners"] = ALIGN_LABELS[x], []
                break
            cmd, _, rest = x.partition(" ")
            if cmd in ("s", "g", "m") and rest:
                pick = rest
            elif x[:1].isdigit():
                cmd, pick = "m", x
            else:
                print("?")
                continue
            ids = []
            for tok in pick.replace(" ", "").split(","):
                if tok.isdigit() and 1 <= int(tok) <= len(it["candidates"]):
                    ids.append(it["candidates"][int(tok) - 1]["id"])
                elif ":" in tok:
                    ids.append(tok)
            if not ids:
                print("?")
                continue
            it["label"] = {"m": "matched", "s": "split", "g": "merged"}[cmd]
            it["partners"] = ids
            break
        _save(f, g)
    print("done")


# ------------------------------------------------------------------ interactive change labelling
def _gold_units(pid: str) -> list[dict]:
    """Row pairs / single rows from the labelled alignment file, deduplicated."""
    g = _load(_f(pid, "align"))
    units, seen = [], set()
    for it in g["items"]:
        if it["label"] is None or it["unsure"]:
            continue
        if it["label"] in ("removed", "added"):
            pairs = [(it["id"], None)] if it["side"] == "old" else [(None, it["id"])]
        else:
            pairs = [((it["id"], p) if it["side"] == "old" else (p, it["id"])) for p in it["partners"]]
        for o, n in pairs:
            if (o, n) not in seen:
                seen.add((o, n))
                units.append({"old": o, "new": n, "align_label": it["label"]})
    return units


def cmd_changes(a) -> None:
    p = _pair(a.pair)
    f = _f(p["id"], "change", a.second)
    old, new = pair_rows(p)
    g = _load(f) if f.exists() else {"pair": p["id"], "split": p["split"], "labeller": a.who, "items": []}
    have = {(i["old"], i["new"]) for i in g["items"]}
    for u in _gold_units(p["id"]):
        if (u["old"], u["new"]) not in have:
            g["items"].append({**u, "changes": None})
    _save(f, g)
    todo = [i for i in g["items"] if i["changes"] is None]
    print(f"{len(todo)} of {len(g['items'])} units left. Enter changes one per line as\n"
          f"   <op> <impact>[+secondary] [column]      e.g.  cell_edit V+S charge   |  row_add A\n"
          f"empty line = done with this unit (no line at all = no change), q = quit. ops: {', '.join(OPS)}")
    for it in todo:
        o, n = old.get(it["old"]) if it["old"] else None, new.get(it["new"]) if it["new"] else None
        print("\n" + "=" * 100 + f"\n[{it['align_label']}]")
        print(f"OLD {it['old']}\n  " + (o.text() if o else "(none)"))
        print(f"NEW {it['new']}\n  " + (n.text() if n else "(none)"))
        changes = []
        while True:
            x = _ask("+ ")
            if x == "q":
                _save(f, g)
                return
            if not x:
                break
            parts = x.split()
            if len(parts) < 2 or parts[0] not in OPS:
                print("?  <op> <impact>[+secondary] [column]")
                continue
            imp = parts[1].upper().split("+")
            if any(i not in "NVCAS" or len(i) != 1 for i in imp):
                print("impact must be N V C A S")
                continue
            col = parts[2] if len(parts) > 2 else None
            changes.append({"operation": parts[0], "impact": imp[0], "secondary": imp[1:], "column": col,
                            "old": (o.values.get(col) if o and col else None), "new": (n.values.get(col) if n and col else None)})
        it["changes"] = changes
        _save(f, g)
    print("done")


# ------------------------------------------------------------------ second labeller and kappa
def cmd_second(a) -> None:
    rng = random.Random(a.seed)
    src = _load(_f(a.pair, "align"))
    items = [dict(it, label=None, partners=[], unsure=False, comment="") for it in src["items"]]
    k = max(1, round(0.2 * len(items)))
    _save(_f(a.pair, "align", True), {**src, "labeller": None, "items": rng.sample(items, k)})
    if _f(a.pair, "change").exists():
        ch = _load(_f(a.pair, "change"))
        units = [dict(u, changes=None) for u in ch["items"]]
        _save(_f(a.pair, "change", True), {**ch, "labeller": None, "items": rng.sample(units, max(1, round(0.2 * len(units))))})
    print("second-labeller copies written (labels blanked)")


def cohen_kappa(a: list[str], b: list[str]) -> float | None:
    if not a:
        return None
    labels = sorted(set(a) | set(b))
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in labels)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)


def kappa_report() -> dict:
    al_a, al_b, im_a, im_b = [], [], [], []
    for f in sorted(ALIGN_DIR.glob("*.second.json")):
        first = {it["id"]: it for it in _load(f.with_name(f.name.replace(".second", "")))["items"]}
        for it in _load(f)["items"]:
            o = first.get(it["id"])
            if o and o["label"] and it["label"] and not (o["unsure"] or it["unsure"]):
                al_a.append(f"{o['label']}:{','.join(sorted(o['partners']))}")
                al_b.append(f"{it['label']}:{','.join(sorted(it['partners']))}")
    for f in sorted(CHANGE_DIR.glob("*.second.json")):
        first = {(u["old"], u["new"]): u for u in _load(f.with_name(f.name.replace(".second", "")))["items"]}
        for u in _load(f)["items"]:
            o = first.get((u["old"], u["new"]))
            if o and o["changes"] is not None and u["changes"] is not None:
                # compare the main impact of the unit (first change, or "none")
                im_a.append(o["changes"][0]["impact"] if o["changes"] else "none")
                im_b.append(u["changes"][0]["impact"] if u["changes"] else "none")
    return {"alignment": {"n": len(al_a), "kappa": cohen_kappa(al_a, al_b)},
            "impact": {"n": len(im_a), "kappa": cohen_kappa(im_a, im_b)}}


def cmd_kappa(a) -> None:
    print(json.dumps(kappa_report(), indent=1))


def cmd_status(a) -> None:
    tot_pairs = tot_changes = 0
    for p in load_pairs():
        fa, fc = _f(p["id"], "align"), _f(p["id"], "change")
        na = nc = 0
        if fa.exists():
            na = sum(1 for it in _load(fa)["items"] if it["label"] and not it["unsure"])
        if fc.exists():
            nc = sum(len(u["changes"] or []) for u in _load(fc)["items"])
        tot_pairs += na
        tot_changes += nc
        print(f"{p['id']:28s} {p['split']:5s} aligned items={na:4d}  changes={nc:4d}")
    print(f"total: {tot_pairs} row-pair items (target 300), {tot_changes} changes (target 150)")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample"); s.add_argument("--pair", required=True); s.add_argument("--n-old", type=int, default=40)
    s.add_argument("--n-new", type=int, default=20); s.add_argument("--seed", type=int, default=7); s.add_argument("--force", action="store_true")
    for name in ("label", "changes"):
        s = sub.add_parser(name); s.add_argument("--pair", required=True); s.add_argument("--who", default="Ali")
        s.add_argument("--second", action="store_true")
    s = sub.add_parser("second"); s.add_argument("--pair", required=True); s.add_argument("--seed", type=int, default=11)
    sub.add_parser("kappa"); sub.add_parser("status")
    a = ap.parse_args()
    {"sample": cmd_sample, "label": cmd_label, "changes": cmd_changes, "second": cmd_second,
     "kappa": cmd_kappa, "status": cmd_status}[a.cmd](a)


if __name__ == "__main__":
    main()
