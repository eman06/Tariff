"""T3: vision-language fallback for pages whose text layer cannot be trusted.

    python -m flow_a.vlm --docs nbp_2026h2            # needs GEMINI_API_KEY in .env or the environment
    python -m flow_a.vlm --docs nbp_2026h2 --dry-run  # list the pages that would be sent, no API call

Takes the Docling output, sends every page flagged by text_quality (needs_vlm) to
Gemini as an image, and replaces Docling's tables on those pages with the model's
transcription. Writes data/canonical/<doc>.docling_vlm.json plus a JSONL log of
every call (latency, tokens, cost) used for perf_a.json.

The model only transcribes what is printed. It is told not to compute, convert or
summarise; numbers are parsed afterwards by flow_a.value_parser like any other cell.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

import pymupdf
from pydantic import BaseModel, ValidationError

from common.schema import CanonicalDocument, Cell, Table
from flow_a.canonical import canonicalise
from flow_a.extractors import _with_values

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CANON = ROOT / "data" / "canonical"

# Gemini 2.5 Flash was retired (closed to new keys, 404 on new calls) in December 2026; Flow C moved to
# Gemini 3.5 Flash-Lite at the same time, so Flow A uses the same model. Override with VLM_MODEL.
MODEL = os.environ.get("VLM_MODEL", "gemini-3.5-flash-lite")
PRICE_IN, PRICE_OUT = 0.30, 2.50          # USD per 1M tokens, Gemini 3.5 Flash-Lite list price (output includes thinking)
DPI = 150

PROMPT = """You are transcribing one page of a Pakistani bank's Schedule of Charges.
Return every table on the page as a grid of rows and columns, in reading order.
Rules:
- Copy text exactly as printed, including "Rs.", "/-", "%", "per annum", footnote asterisks.
- Do not calculate, convert, translate, correct or summarise anything.
- A merged cell: put its text in the top-left position and "" in the positions it covers.
- The first row(s) of a table are its header if the page prints a header.
- Skip running page headers/footers and the page number.
- If a cell is unreadable write "[illegible]". If the page has no table return {"tables": []}."""

SCHEMA = {"type": "OBJECT", "properties": {"tables": {"type": "ARRAY", "items": {"type": "OBJECT", "properties": {
    "header_rows": {"type": "INTEGER"},
    "rows": {"type": "ARRAY", "items": {"type": "ARRAY", "items": {"type": "STRING"}}}},
    "required": ["rows"]}}}, "required": ["tables"]}


class VTable(BaseModel):
    header_rows: int = 0
    rows: list[list[str]]


class VPage(BaseModel):
    tables: list[VTable]


def load_env() -> None:
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())


def call_gemini(png: bytes, key: str) -> tuple[VPage, dict]:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = {"contents": [{"parts": [{"text": PROMPT},
                                    {"inline_data": {"mime_type": "image/png", "data": base64.b64encode(png).decode()}}]}],
            "generationConfig": {"temperature": 0, "responseMimeType": "application/json", "responseSchema": SCHEMA}}
    last_err = None
    for attempt in range(2):                                   # one retry on schema failure
        req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                     headers={"Content-Type": "application/json", "x-goog-api-key": key})
        t0 = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                resp = json.loads(r.read())
        except urllib.error.HTTPError as e:
            last_err = f"HTTP {e.code}: {e.read()[:200]!r}"
            time.sleep(2 * (attempt + 1))
            continue
        secs = time.perf_counter() - t0
        usage = resp.get("usageMetadata", {})
        tin, tout = usage.get("promptTokenCount", 0), usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        meta = {"model": MODEL, "seconds": round(secs, 3), "tokens_in": tin, "tokens_out": tout,
                "cost_usd": round(tin * PRICE_IN / 1e6 + tout * PRICE_OUT / 1e6, 6), "attempt": attempt + 1}
        try:
            text = resp["candidates"][0]["content"]["parts"][0]["text"]
            return VPage.model_validate_json(text), meta
        except (KeyError, IndexError, ValidationError) as e:
            last_err = f"schema: {e!s}"[:200]
    raise RuntimeError(last_err or "no response")


def vtable_to_table(doc_id: str, page: int, k: int, vt: VTable) -> Table:
    width = max((len(r) for r in vt.rows), default=0)
    cells = [Cell(row=r, col=c, text=" ".join(txt.split()), is_header=r < vt.header_rows)
             for r, row in enumerate(vt.rows) for c, txt in enumerate(row + [""] * (width - len(row)))]
    return Table(table_id=f"{doc_id}:p{page}:t{k}", page=page, n_rows=len(vt.rows), n_cols=width,
                 header_rows=vt.header_rows, cells=_with_values(cells))


def apply_fallback(base: CanonicalDocument, pdf: Path, flagged: list[int], key: str, log: Path) -> CanonicalDocument:
    """Replace the tables on flagged pages with the model's transcription; log every call."""
    done: dict[int, list[Table]] = {}
    t0 = time.perf_counter()
    with pymupdf.open(pdf) as d, log.open("w", encoding="utf-8") as lg:
        for pg in flagged:
            png = d[pg - 1].get_pixmap(dpi=DPI).tobytes("png")
            try:
                vp, meta = call_gemini(png, key)
            except RuntimeError as e:
                lg.write(json.dumps({"page": pg, "error": str(e)}) + "\n")
                print(f"  p{pg}: FAILED ({e}); keeping Docling's tables")
                continue
            done[pg] = [vtable_to_table(base.doc_id, pg, k, vt) for k, vt in enumerate(vp.tables)]
            lg.write(json.dumps({"page": pg, "tables": len(vp.tables), **meta}) + "\n")
            print(f"  p{pg}: {len(vp.tables)} tables  {meta['seconds']}s  ${meta['cost_usd']}")
    tables = [t for t in base.tables if t.page not in done] + [t for ts in done.values() for t in ts]
    out = CanonicalDocument(doc_id=base.doc_id, parser="docling_vlm",
                            parser_version=f"{base.parser} {base.parser_version} + {MODEL}",
                            n_pages=base.n_pages, tables=sorted(tables, key=lambda t: (t.page, t.table_id)),
                            seconds=round(base.seconds + time.perf_counter() - t0, 3))
    return canonicalise(out, pdf)


def run(doc_id: str, key: str | None, dry_run: bool) -> None:
    base_file = CANON / f"{doc_id}.docling.json"
    pages_file = CANON / f"{doc_id}.pages.json"
    if not base_file.exists() or not pages_file.exists():
        raise SystemExit(f"run `python -m flow_a.run_extraction --parsers docling --docs {doc_id}` first")
    base = CanonicalDocument.model_validate_json(base_file.read_text(encoding="utf-8"))
    flagged = [p["page"] for p in json.loads(pages_file.read_text(encoding="utf-8")) if p["needs_vlm"]]
    print(f"{doc_id}: {len(flagged)} pages flagged for the vision fallback: {flagged}")
    if dry_run or not flagged:
        return
    if not key:
        raise SystemExit("GEMINI_API_KEY is not set (put it in .env; never commit it)")
    out = apply_fallback(base, RAW / f"{doc_id}.pdf", flagged, key, CANON / f"{doc_id}.docling_vlm.calls.jsonl")
    (CANON / f"{doc_id}.docling_vlm.json").write_text(out.model_dump_json(indent=1), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--docs", nargs="+", required=True)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    load_env()
    for doc in args.docs:
        run(doc, os.environ.get("GEMINI_API_KEY"), args.dry_run)


if __name__ == "__main__":
    main()
