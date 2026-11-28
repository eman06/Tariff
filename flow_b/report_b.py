"""perf_b.json and errors_b.json for the dashboard.

    python -m flow_b.report_b

perf_b: median / p95 latency and cost per LLM call, from data/flow_b/llm_calls.jsonl (every call
made by models.ask). n = number of calls of that task on that backend.

errors_b: failures found by running the pipeline on the real pairs. Entries checked against gold
labels are "verified"; entries seen in pipeline output but not yet checked against gold are "observed".
"""
from __future__ import annotations

import json
from collections import defaultdict
from dataclasses import asdict

import numpy as np

from flow_b import align
from flow_b.evalcommon import OWNER, ROOT, gold_alignment, gold_links, now, test_pairs, write
from flow_b.models import BACKENDS, LOG
from flow_b.rows import load_doc

TASKS = {"tiebreak": "E2 grey-zone tie-break (1 of top-3 or none)", "impact": "E3 impact classifier (N/V/C/A/S)"}


def perf() -> dict:
    calls = defaultdict(list)
    if LOG.exists():
        for line in LOG.read_text(encoding="utf-8").splitlines():
            c = json.loads(line)
            if c["task"] in TASKS:
                calls[(c["task"], c["backend"], c["model"])].append(c)
    rows = []
    for (task, backend, model), cs in sorted(calls.items()):
        failed = sum(str(c.get("error") or "").startswith("transport") and not c["valid"] for c in cs)
        cs = [c for c in cs if not (str(c.get("error") or "").startswith("transport") and not c["valid"])]
        if not cs:
            continue
        sec = np.array([c["seconds"] for c in cs])
        cost = np.array([c["cost_usd"] for c in cs])
        valid = sum(c["valid"] for c in cs)
        rows.append({"component": TASKS[task], "owner": OWNER, "unit": "seconds per call", "n": len(cs),
                     "median": round(float(np.median(sec)), 3), "p95": round(float(np.percentile(sec, 95)), 3),
                     "cost_usd_per_request": round(float(cost.mean()), 6), "where": BACKENDS[backend]["where"] if BACKENDS[backend]["model"] == model else model,
                     "note": f"n = LLM calls; {valid}/{len(cs)} returned schema-valid JSON; "
                             f"mean tokens in/out {np.mean([c['prompt_tokens'] for c in cs]):.0f}/"
                             f"{np.mean([c['completion_tokens'] for c in cs]):.0f}"
                             + ("; local CPU, no GPU" if backend == "local" else "; list price")
                             + (f"; {failed} calls that never reached the model left out" if failed else "")})
    return {"owner": OWNER, "updated": now(), "rows": rows}


def _gibberish(t: str) -> bool:
    toks = t.split()
    return len(toks) >= 8 and sum(len(x) <= 2 for x in toks) / len(toks) > 0.5


def errors() -> dict:
    errs = []
    pairs = align.load_pairs()
    # 1. documents where the PyMuPDF extractor finds no tables at all
    for p in pairs:
        for doc in (p["old"], p["new"]):
            d = load_doc(doc)
            if d is not None and not d.tables:
                dl = load_doc(doc, "docling")
                errs.append({"stage": "E2", "owner": OWNER, "status": "observed", "item": f"{p['id']} / {doc}",
                             "cause": "no tables extracted",
                             "detail": f"PyMuPDF finds 0 tables on {d.n_pages} pages, so the pair cannot be aligned from PyMuPDF output"
                                       + (f"; Docling finds {len(dl.tables)}" if dl else "; Docling output not available yet"),
                             "planned_fix": "pair is aligned on Docling rows (pairs.json parser=docling); scanned pages need the VLM fallback from Flow A"})
    # 2. Meezan's own list vs our records (recall check, not labels)
    mc = ROOT / "data" / "flow_b" / "meezan_check.json"
    if mc.exists():
        m = json.loads(mc.read_text(encoding="utf-8"))
        missed = [e["entry"] for e in m["entries"] if not e["found"]]
        if missed:
            errs.append({"stage": "E3", "owner": OWNER, "status": "observed", "item": m["pair"],
                         "cause": "change not found",
                         "detail": f"{len(missed)}/{m['list_entries']} changes in Meezan's published list have no structural record; "
                                   f"e.g. '{missed[0][:90]}'. Before the text-line row builder (pages with no ruled table) 16/26 were missed; "
                                   f"the rest still need checking against the PDF.",
                         "planned_fix": "add a text-line row builder (label ... amount on one line) for pages with no tables; ask Flow A for layout-based table detection"})
    # 3. alignment output: table match rate and garbled cells
    for p in pairs:
        al = align.align_pair(p, "hungarian")
        if al is None:
            continue
        d = asdict(al)
        tm = sum(l["kind"] == "matched" for l in d["tables"])
        n_old = sum(1 for l in d["tables"] if l["old"])
        if n_old and tm / n_old < 0.6:
            errs.append({"stage": "E2", "owner": OWNER, "status": "observed", "item": p["id"], "cause": "table split differs",
                         "detail": f"only {tm}/{n_old} old tables matched; the extractor cuts the two versions into different tables "
                                   f"({n_old} vs {sum(1 for l in d['tables'] if l['new'])}), so rows fall to the global 'moved' pass",
                         "planned_fix": "match rows across all tables of a section, not only inside matched tables"})
        olds, news = align.pair_rows(p)
        rem = [olds[l["old"]] for l in d["rows"] if l["kind"] == "removed"]
        add = [news[l["new"]] for l in d["rows"] if l["kind"] == "added"]
        if rem and add:
            from rapidfuzz import fuzz, process
            from flow_b.rows import norm
            al = [norm(r.path[-1]) for r in add]
            near = [(r, add[m[2]]) for r in rem if len(norm(r.path[-1]).split()) >= 4
                    and (m := process.extractOne(norm(r.path[-1]), al, scorer=fuzz.token_sort_ratio)) and m[1] >= 90]
            if len(near) >= 5:
                o, n = near[0]
                errs.append({"stage": "E2", "owner": OWNER, "status": "observed", "item": f"{p['id']} {o.rid}",
                             "cause": "likely missed match",
                             "detail": f"{len(near)}/{len(rem)} removed rows have an added row with a near-identical label "
                                       f"(e.g. '{o.path[-1][:60]}' p{o.page} vs p{n.page}); the row was left over after table matching and its "
                                       f"score with heading and values fell below the moved threshold. Likely missed matches, not real removals",
                             "planned_fix": "score rows on the label's first clause as well as the full label; check on the dev pair before using it"})
        bad =[l for l in d["rows"] if l["old"] and l["new"] and l["kind"] == "matched"
               and any(_gibberish(v) for v in list(olds[l["old"]].values.values()) + list(news[l["new"]].values.values()))]
        if bad:
            errs.append({"stage": "E3", "owner": OWNER, "status": "observed", "item": f"{p['id']} {bad[0]['old']}",
                         "cause": "garbled cell text",
                         "detail": f"{len(bad)} matched rows contain rotated/garbled text (e.g. 'R t eecep i rr sp'); any edit in them "
                                   f"becomes a spurious cell change",
                         "planned_fix": "drop tokens from rotated text spans before building rows; prefer Docling cells"})
    # 4. verified errors from gold alignments (test pairs)
    for p in test_pairs():
        g = gold_alignment(p["id"])
        if not g:
            continue
        al = align.align_pair(p, "hungarian")
        if al is None:
            continue
        glinks, olds, news = gold_links(g["items"])
        pred = {(l.old, l.new) for l in al.rows if l.old in olds or l.new in news}
        pred_by_old = {o: n for o, n in pred if o}
        by_cause = defaultdict(list)
        for o, n in glinks:
            if not o or (o, n) in pred:
                continue
            got = pred_by_old.get(o)
            cause = "alignment miss" if got is None and n else "wrong match" if n else "false match"
            by_cause[cause].append((o, n, got))
        fixes = {"alignment miss": "lower the row threshold for rows inside the same section; add the LLM tie-break below 0.55",
                 "wrong match": "add value-profile agreement to the row score; send near-ties (< 0.05 apart) to the LLM",
                 "false match": "raise the minimum score for rows whose label shares only the section heading"}
        for cause, xs in by_cause.items():
            o, n, got = xs[0]
            errs.append({"stage": "E2", "owner": OWNER, "status": "verified", "item": f"{p['id']} {o}",
                         "cause": cause, "detail": f"{len(xs)} gold links of this kind; e.g. gold {o} -> {n}, predicted {got}",
                         "planned_fix": fixes[cause]})
    return {"owner": OWNER, "updated": now(), "errors": errs}


def main() -> None:
    p = perf()
    if p["rows"]:
        print(f"wrote {write('perf_b', p)} ({len(p['rows'])} rows)")
    else:
        print("no LLM calls logged yet -> perf_b.json not written (run python -m flow_b.bench)")
    e = errors()
    print(f"wrote {write('errors_b', e)} ({len(e['errors'])} errors)")


if __name__ == "__main__":
    main()
