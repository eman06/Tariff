"""Retrieval units: one CellDoc per value cell, "row path | column header | value".

    cells = build_cells("gold")                       # gold/pages/*.json (oracle tables)
    cells = build_cells("canonical", parser="pymupdf")   # data/canonical/<doc>.pymupdf.json

Gold grids carry no header flags, so the layout is read with fixed rules:
  * leading rows with one filled cell (page titles) are skipped when a header follows; header rows are
    the next rows (at most 3) whose cells are all short text with no charge in them;
  * label columns come from flow_a.canonical.label_columns (leading text columns); empty labels are
    filled down as in flow_a.canonical.fill_down;
  * a body row with no value cell ("3. Import Collection/Contract Bills") is a section row: its last
    filled cell (if at most 90 characters; longer ones are notes) becomes the first path element of
    the rows below it, until the next section row;
  * serial-number columns (before the labels, or headed "S#", "Page No.", "GL ...") and columns of
    ledger codes ("PL52314") are not values.
Canonical tables use their own header_rows, label_cols and row paths (schema 1.1) when present.

Ids: table "<doc_id>:p<page>:t<k>" (k = 0-based position of the table on the page, as in
flow_a.extractors), cell "<table_id>:r<row>:c<col>" with row/col indices into the original grid. Gold
and parser table ids only coincide when both found the same tables on the page.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from common.schema import CanonicalDocument
from flow_a.canonical import MARKER, fill_down, label_columns, norm_key, to_grid
from flow_a.value_parser import parse_value
from flow_c.contracts import CellDoc

ROOT = Path(__file__).resolve().parents[1]
GOLD_PAGES = ROOT / "gold" / "pages"
CANON = ROOT / "data" / "canonical"
MANIFEST = ROOT / "corpus" / "manifest.json"
NOT_VALUE_HEADER = re.compile(r"^(s\.?\s*#|s\.?\s*no\.?|sr\.?(\s*no\.?)?|no\.?|#|page(\s*no\.?)?|gl\b.*)$", re.I)
CODE = re.compile(r"^[A-Z]{1,4}\d{4,}$|^\d{5,}$")   # ledger codes such as "PL52314", "55517"
MAX_HEADER_CHARS = 60
MAX_SECTION_CHARS = 90


def _families() -> dict[str, str]:
    docs = json.loads(MANIFEST.read_text(encoding="utf-8"))["documents"]
    return {d["id"]: d["family"] for d in docs}


def _filled(row: list[str]) -> list[int]:
    return [k for k, x in enumerate(row) if x.strip()]


def _code_column(body: list[list[str]], k: int) -> bool:
    """Mostly ledger codes, at least one with a letter prefix (so a column of bare amounts never qualifies)."""
    vals = [r[k].strip() for r in body if r[k].strip()]
    return (bool(vals) and sum(bool(CODE.match(v)) for v in vals) / len(vals) >= 0.6
            and any(CODE.match(v) and v[0].isalpha() for v in vals))


def _is_header(row: list[str]) -> bool:
    cells = [row[k] for k in _filled(row)]
    return len(cells) >= 2 and all(len(x) <= MAX_HEADER_CHARS and parse_value(x).kind == "text" for x in cells)


def _layout(grid: list[list[str]]) -> tuple[int, int]:
    """(first header row, number of header rows) for a gold grid."""
    first = 0
    while first < min(2, len(grid) - 1) and len(_filled(grid[first])) == 1:
        first += 1
    n = 0
    while n < 3 and first + n < len(grid) - 1 and _is_header(grid[first + n]):
        n += 1
    return (first, n) if n else (0, 0)


def _cells_from_grid(grid: list[list[str]], *, table_id: str, doc_id: str, family: str, page: int,
                     first: int, header_rows: int, label_cols: list[int] | None = None,
                     paths: dict[int, list[str]] | None = None) -> list[CellDoc]:
    n_cols = max((len(r) for r in grid), default=0)
    if n_cols < 2:          # a one-column block has labels or notes but no label/value pair
        return []
    grid = [list(r) + [""] * (n_cols - len(r)) for r in grid]
    body0 = first + header_rows
    lab = label_cols or label_columns(grid[first:], header_rows)
    lab = [k for k in lab if k < n_cols - 1] or [0]
    headers = [" / ".join(grid[r][k].strip() for r in range(first, body0) if grid[r][k].strip()) for k in range(n_cols)]
    values = [k for k in range(n_cols) if k not in lab and k > min(lab)
              and not NOT_VALUE_HEADER.match(headers[k]) and not _code_column(grid[body0:], k)]
    filled = [r[:] for r in grid]
    if paths is None:
        fill_down(filled[first:], lab, header_rows)

    out: list[CellDoc] = []
    section = None
    for r in range(body0, len(filled)):
        row = filled[r]
        vals = [k for k in values if row[k].strip()]
        if not vals:
            labels = [row[k] for k in _filled(row)]
            if paths is None and labels and len(labels[-1]) <= MAX_SECTION_CHARS:   # longer ones are notes
                section = MARKER.sub("", labels[-1]).strip()
            continue
        if paths is not None:
            path = paths.get(r, [])
        else:
            raw = ([section] if section else []) + [MARKER.sub("", row[k]).strip() for k in lab if row[k].strip()]
            path = [p for i, p in enumerate(raw) if p and (i == 0 or norm_key(p) != norm_key(raw[i - 1]))]
        for k in vals:
            text = " ".join(grid[r][k].split())
            out.append(CellDoc(cell_id=f"{table_id}:r{r}:c{k}", doc_id=doc_id, family=family, page=page,
                               table_id=table_id, row_path=path, column=headers[k], value_text=text,
                               value=parse_value(text)))
    return out


def _gold_cells(families: dict[str, str]) -> list[CellDoc]:
    out: list[CellDoc] = []
    for f in sorted(GOLD_PAGES.glob("*.json")):
        g = json.loads(f.read_text(encoding="utf-8"))
        for k, t in enumerate(g["tables"]):
            grid = [[x or "" for x in row] for row in t["rows"]]
            if not grid:
                continue
            first, hdr = _layout(grid)
            tid = f"{g['doc_id']}:p{g['page']}:t{k}"
            out += _cells_from_grid(grid, table_id=tid, doc_id=g["doc_id"], family=families.get(g["doc_id"], ""),
                                    page=g["page"], first=first, header_rows=hdr)
    return out


def _canonical_cells(parser: str, families: dict[str, str]) -> list[CellDoc]:
    out: list[CellDoc] = []
    for doc_id, family in families.items():
        f = CANON / f"{doc_id}.{parser}.json"
        if not f.exists():
            continue
        doc = CanonicalDocument.model_validate_json(f.read_text(encoding="utf-8"))
        for t in doc.tables:
            grid = to_grid(t)
            if not grid:
                continue
            paths = {row.row: row.path for row in t.rows} if t.rows else None
            out += _cells_from_grid(grid, table_id=t.table_id, doc_id=doc_id, family=family, page=t.page,
                                    first=0, header_rows=t.header_rows, label_cols=t.label_cols or None, paths=paths)
    return out


def build_cells(source: str = "gold", parser: str = "pymupdf") -> list[CellDoc]:
    """All value cells of the corpus from the gold tables or from one parser's canonical output."""
    families = _families()
    if source == "gold":
        return _gold_cells(families)
    if source == "canonical":
        return _canonical_cells(parser, families)
    raise ValueError(f"unknown source {source!r} (gold | canonical)")
