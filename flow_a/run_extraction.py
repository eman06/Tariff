"""Run the extractors over the corpus and write canonical JSON.

    python -m flow_a.run_extraction --parsers pymupdf docling

Outputs data/canonical/<doc_id>.<parser>.json (schema v1) and
data/canonical/<doc_id>.pages.json (text-layer quality per page).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from common.schema import CanonicalDocument
from flow_a.canonical import canonicalise
from flow_a.extractors import extract_docling, extract_pymupdf, page_infos

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "data" / "canonical"
EXTRACT = {"pymupdf": extract_pymupdf, "docling": extract_docling}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--parsers", nargs="+", default=["pymupdf"], choices=list(EXTRACT))
    ap.add_argument("--docs", nargs="*", help="doc ids (default: every PDF in data/raw)")
    ap.add_argument("--force", action="store_true", help="re-run even if output exists")
    ap.add_argument("--canonical-only", action="store_true",
                    help="rebuild row paths / footnotes / stitching from existing outputs without re-parsing")
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    pdfs = sorted(RAW.glob("*.pdf"))
    if args.docs:
        pdfs = [p for p in pdfs if p.stem in args.docs]
    for pdf in pdfs:
        doc_id = pdf.stem
        pages_file = OUT / f"{doc_id}.pages.json"
        if args.force or not pages_file.exists():
            infos, n = page_infos(pdf)
            pages_file.write_text(json.dumps([i.model_dump() for i in infos], indent=1), encoding="utf-8")
        for name in args.parsers:
            out = OUT / f"{doc_id}.{name}.json"
            if args.canonical_only:
                if out.exists():
                    cd = canonicalise(CanonicalDocument.model_validate_json(out.read_text(encoding="utf-8")), pdf)
                    out.write_text(cd.model_dump_json(indent=1), encoding="utf-8")
                    print(f"canonical {out.name}: {sum(len(t.rows) for t in cd.tables)} row paths, "
                          f"{sum(1 for t in cd.tables if t.continued_from)} stitched, "
                          f"{sum(len(t.footnotes) for t in cd.tables)} footnotes")
                continue
            if out.exists() and not args.force:
                print(f"skip {out.name}")
                continue
            try:
                cd = canonicalise(EXTRACT[name](pdf, doc_id), pdf)
            except Exception as e:  # record the failure; it is an E1 error case
                print(f"FAIL {doc_id} {name}: {e!r}")
                (OUT / f"{doc_id}.{name}.error.txt").write_text(repr(e), encoding="utf-8")
                continue
            out.write_text(cd.model_dump_json(indent=1), encoding="utf-8")
            print(f"{doc_id:28s} {name:8s} pages={cd.n_pages:3d} tables={len(cd.tables):4d} "
                  f"cells={sum(len(t.cells) for t in cd.tables):6d} {cd.seconds:7.1f}s")


if __name__ == "__main__":
    main()
