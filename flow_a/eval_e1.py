"""Build the E1 (table extraction) results for the dashboard.

    python -m flow_a.eval_e1

Writes dashboard/data/e1.json, perf_a.json and errors_a.json. Every number is
computed from files in data/canonical and gold/; nothing is typed in by hand.
Gold-based metrics appear only for pages an annotator marked verified.
"""
from __future__ import annotations

import json
import statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from flow_a.gold import (PARSERS, available_parsers, bag_prf, cell_bag, draft_pages, load_canon, page_tables, score,
                          verified_pages)
from flow_a.text_quality import THRESHOLDS

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "data" / "canonical"
OUT = ROOT / "dashboard" / "data"
MANIFEST = json.loads((ROOT / "corpus" / "manifest.json").read_text(encoding="utf-8"))
GOLD_TARGET = 50


def pct(xs, q):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * q
    lo, hi = int(k), min(int(k) + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    docs = sorted(p.name.split(".")[0] for p in CANON.glob("*.pages.json"))
    meta = {d["id"]: d for d in MANIFEST["documents"]}

    corpus, text_layer = [], []
    for d in docs:
        infos = json.loads((CANON / f"{d}.pages.json").read_text(encoding="utf-8"))
        c = Counter(i["text_layer"] for i in infos)
        corpus.append({"doc_id": d, "bank": meta.get(d, {}).get("bank"), "kind": meta.get(d, {}).get("kind"),
                       "period": meta.get(d, {}).get("period"), "pages": len(infos)})
        text_layer.append({"doc_id": d, "pages": len(infos), "ok": c["ok"], "scanned_ocr": c["scanned_ocr"],
                           "ocr_noisy": c["ocr_noisy"], "empty": c["empty"],
                           "needs_vlm": sum(i["needs_vlm"] for i in infos)})
    missing = [{"doc_id": d["id"], "bank": d["bank"], "reason": d.get("why_manual", "not downloaded")}
               for d in MANIFEST["documents"] if d["id"] not in docs]

    parsers, perf = [], []
    for p in available_parsers() or list(PARSERS):
        rows = []
        for d in docs:
            c = load_canon(d, p)
            if not c:
                continue
            n_cells = sum(len(t["cells"]) for t in c["tables"])
            n_val = sum(1 for t in c["tables"] for x in t["cells"] if x.get("value"))
            pages_with = len({t["page"] for t in c["tables"]})
            rows.append({"doc_id": d, "pages": c["n_pages"], "tables": len(c["tables"]), "cells": n_cells,
                         "parsed_values": n_val, "pages_with_tables": pages_with, "seconds": c["seconds"],
                         "sec_per_page": round(c["seconds"] / max(c["n_pages"], 1), 3)})
        if not rows:
            parsers.append({"name": p, "status": "not_run", "docs": []})
            continue
        tot = {k: sum(r[k] for r in rows) for k in ("pages", "tables", "cells", "parsed_values", "seconds")}
        version = load_canon(rows[0]["doc_id"], p)["parser_version"]
        parsers.append({"name": p, "version": version, "status": "ok", "docs": rows, "totals": tot})
        spp = [r["sec_per_page"] for r in rows]
        perf.append({"component": f"E1 table extraction · {p}", "owner": "Eman", "unit": "seconds per page",
                     "n": len(spp), "median": round(statistics.median(spp), 3), "p95": round(pct(spp, 0.95), 3),
                     "cost_usd_per_page": 0.0, "where": "local CPU, per-document average",
                     "note": "Local parser, no API cost. n = documents, not pages."})

    # T3 vision fallback: measured per API call from the call log
    calls = [json.loads(l) for f in CANON.glob("*.docling_vlm.calls.jsonl") for l in f.read_text(encoding="utf-8").splitlines() if l.strip()]
    ok_calls = [c for c in calls if "seconds" in c]
    if ok_calls:
        secs = [c["seconds"] for c in ok_calls]
        costs = [c["cost_usd"] for c in ok_calls]
        perf.append({"component": f"E1 vision fallback · {ok_calls[0]['model']}", "owner": "Eman", "unit": "seconds per page (API call)",
                     "n": len(ok_calls), "median": round(statistics.median(secs), 3), "p95": round(pct(secs, 0.95), 3),
                     "cost_usd_per_page": round(statistics.mean(costs), 6), "where": "Gemini API",
                     "note": f"{len(calls) - len(ok_calls)} failed calls; cost from logged tokens at list price"})

    # inter-parser agreement (not accuracy): only where both parsers ran
    agree, worst = [], []
    if all(any(x["name"] == p and x["status"] == "ok" for x in parsers) for p in PARSERS):
        for d in docs:
            a, b = load_canon(d, "pymupdf"), load_canon(d, "docling")
            if not (a and b):
                continue
            pages = {t["page"] for t in a["tables"]} | {t["page"] for t in b["tables"]}
            for pg in sorted(pages):
                _, _, f, _, na, nb = bag_prf(cell_bag(page_tables(a, pg)), cell_bag(page_tables(b, pg)))
                agree.append(f)
                worst.append((f, d, pg, na, nb))
    agreement = None
    if agree:
        agreement = {"pages_compared": len(agree), "mean_cell_f1": round(statistics.mean(agree), 4),
                     "median_cell_f1": round(statistics.median(agree), 4),
                     "pages_below_0_5": sum(1 for x in agree if x < 0.5),
                     "histogram": [sum(1 for x in agree if lo <= x < lo + 0.1 or (lo == 0.9 and x == 1.0))
                                   for lo in [i / 10 for i in range(10)]]}

    test_pages = verified_pages("test")
    sample_file = ROOT / "gold" / "sample.json"
    sampled = json.loads(sample_file.read_text(encoding="utf-8"))["pages"] if sample_file.exists() else []
    gold = {"target_pages": GOLD_TARGET, "sampled_test": sum(1 for s in sampled if s["split"] == "test"),
            "sampled_dev": sum(1 for s in sampled if s["split"] == "dev"),
            "verified_test": len(test_pages), "verified_dev": len(verified_pages("dev")),
            "metrics": [m for m in (score(p, test_pages) for p in available_parsers()) if m] if test_pages else [],
            "draft_test": len(draft_pages("test")),
            "provisional_metrics": [{k: v for k, v in m.items() if k != "per_page"}
                                    for m in (score(p, draft_pages("test")) for p in available_parsers()) if m],
            "provisional_by_bank": [
                {"bank": bank, "parser": p, **{k: v for k, v in m.items() if k in ("pages", "gold_cells", "precision", "recall", "cell_f1")}}
                for bank in sorted({meta.get(g["doc_id"], {}).get("bank", "?") for g in draft_pages("test")})
                for p in available_parsers()
                if (m := score(p, [g for g in draft_pages("test") if meta.get(g["doc_id"], {}).get("bank") == bank]))],
            "provisional_note": "Scored against labels drafted by an AI assistant from the page images and NOT yet checked by a person. Indicative only; not a reported result.",
            "protocol": "Templates pre-filled from a randomly chosen parser per page; annotator corrects against the page image and sets verified=true. Only verified test pages are scored."}

    status = "complete" if len(test_pages) >= GOLD_TARGET else "partial"
    e1 = {"component": "E1 · Table extraction", "owner": "Eman Ihsan (23i-0530)", "flow": "A",
          "updated": now, "status": status, "corpus": corpus, "missing_documents": missing,
          "text_layer": text_layer, "text_layer_thresholds": THRESHOLDS, "parsers": parsers,
          "agreement": agreement, "gold": gold,
          "metric_definitions": {
              "cell_f1": "Micro-averaged F1 over the multiset of normalised non-empty cell strings on a page, against verified gold.",
              "table_count_acc": "Share of gold pages where the parser found the same number of tables.",
              "shape_acc": "Share of matched tables (in reading order) with the same rows x columns as gold.",
              "agreement": "Cell F1 between PyMuPDF and Docling on the same page. Measures agreement, not correctness."}}
    (OUT / "e1.json").write_text(json.dumps(e1, indent=1), encoding="utf-8")

    errors = []
    # Verified failures (from gold) come first; parser disagreements are candidates only.
    for m in gold["metrics"]:
        for pp in sorted(m["per_page"], key=lambda x: x["f1"])[:5]:
            if pp["f1"] < 0.8:
                errors.append({"stage": "E1", "owner": "Eman", "status": "verified", "item": pp["page"],
                               "cause": "parse", "detail": f"{m['parser']}: cell F1 {pp['f1']} "
                               f"({pp['pred_cells']} predicted vs {pp['gold_cells']} gold cells)",
                               "planned_fix": "inspect page image; route to vision fallback if the text layer is the cause"})
    # Provisional failures from AI-drafted labels: the worst pages per parser, with the annotator's note as the cause.
    notes = {f"{g['doc_id']}_p{g['page']:03d}": g.get("notes", "") for g in draft_pages("test")}
    for p in available_parsers():
        m = score(p, draft_pages("test"))
        for pp in sorted(m["per_page"], key=lambda x: x["f1"])[:5] if m else []:
            errors.append({"stage": "E1", "owner": "Eman", "status": "candidate (unverified)", "item": pp["page"],
                           "cause": f"{p}: low cell F1 vs draft label",
                           "detail": f"cell F1 {pp['f1']} ({pp['pred_cells']} predicted vs {pp['gold_cells']} labelled cells). "
                                     f"Label note: {notes.get(pp['page'], '')[:180]}",
                           "planned_fix": "scanned page → vision fallback (T3); merged/split rows → stitching and row rules; confirm once the label is checked"})
    for f, d, pg, na, nb in sorted(worst)[:10]:
        if f < 0.5:
            errors.append({"stage": "E1", "owner": "Eman", "status": "candidate (unverified)",
                           "item": f"{d}_p{pg:03d}", "cause": "parser disagreement",
                           "detail": f"PyMuPDF {na} cells vs Docling {nb} cells, agreement F1 {f:.2f}",
                           "planned_fix": "add page to the gold sample; decide which parser is wrong"})
    for t in text_layer:
        if t["needs_vlm"]:
            errors.append({"stage": "E1", "owner": "Eman", "status": "observed", "item": t["doc_id"],
                           "cause": "scanned / OCR text layer",
                           "detail": f"{t['needs_vlm']} of {t['pages']} pages flagged for the vision fallback "
                                     f"(scanned_ocr={t['scanned_ocr']}, ocr_noisy={t['ocr_noisy']}, empty={t['empty']})",
                           "planned_fix": "T3: send flagged pages to the vision-language model (week 2)"})
    (OUT / "errors_a.json").write_text(json.dumps({"owner": "Eman", "updated": now, "errors": errors}, indent=1), encoding="utf-8")
    (OUT / "perf_a.json").write_text(json.dumps({"owner": "Eman", "updated": now, "rows": perf}, indent=1), encoding="utf-8")
    print(f"e1.json: status={status}, parsers={[p['name'] + ':' + p['status'] for p in parsers]}, "
          f"verified gold test pages={len(test_pages)}, errors={len(errors)}")


if __name__ == "__main__":
    main()
