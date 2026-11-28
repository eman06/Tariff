"""Turn raw extracted tables into canonical tables (schema 1.1).

Steps, all deterministic:
  1. expand merged cells into a full grid (labels spanning several rows are copied down);
  2. find label columns (cells that name a service rather than give a charge);
  3. fill empty label cells downwards when the row still carries values
     (PDF tables often print "Pay Order" once for Customer / Non-customer sub-rows);
  4. build each body row's label path  [section heading, service, sub-service, ...]  and its key;
  5. link footnote markers (*, **, (a), 1) in cells to footnote lines printed under the table;
  6. stitch tables that continue across pages (same column count, header repeated or absent).

The key built in step 4 is what Flow B aligns on, so it ignores row order.
"""
from __future__ import annotations

import re
from pathlib import Path

import pymupdf

from common.schema import CanonicalDocument, Footnote, Row, Table
from flow_a.value_parser import parse_value

MARKER = re.compile(r"\s*(\*{1,3})\s*$")                       # footnote marker at the end of a cell
FOOT_LINE = re.compile(r"^\s*(\*{1,3}|notes?\s*[:.-])\s*(.{4,})$", re.I)  # "* text", "Note: text"
RUNNING_HEADER = re.compile(r"contents|schedule of (bank )?charges|page \d+", re.I)   # repeated page furniture
SERIAL = re.compile(r"^\s*(\d+(\.\d+)*|[ivxlc]+|[a-z])[.)]?\s*$", re.I)


def norm_key(s: str) -> str:
    s = MARKER.sub("", s or "")
    s = re.sub(r"[^\w%/&.,-]+", " ", s.lower())
    return " ".join(s.split())


def to_grid(t: Table) -> list[list[str]]:
    g = [["" for _ in range(t.n_cols)] for _ in range(t.n_rows)]
    for c in t.cells:
        for r in range(c.row, min(c.row + c.row_span, t.n_rows)):
            for k in range(c.col, min(c.col + c.col_span, t.n_cols)):
                if not g[r][k]:
                    g[r][k] = c.text
    return g


def label_columns(grid: list[list[str]], header_rows: int) -> list[int]:
    body = grid[header_rows:] or grid
    cols = []
    for k in range(len(grid[0]) if grid else 0):
        vals = [row[k] for row in body if row[k].strip()]
        if not vals:
            continue
        serial = sum(bool(SERIAL.match(v)) for v in vals) / len(vals)
        texty = sum(parse_value(v).kind == "text" for v in vals) / len(vals)
        if serial < 0.6 and texty >= 0.6:
            cols.append(k)
        elif cols:          # label columns are the leading text columns; stop at the first value column
            break
    return cols[:3] if cols else [0]


def fill_down(grid: list[list[str]], label_cols: list[int], header_rows: int) -> None:
    value_cols = [k for k in range(len(grid[0])) if k not in label_cols] if grid else []
    for r in range(header_rows + 1, len(grid)):
        has_value = any(grid[r][k].strip() for k in value_cols)
        if not has_value:
            continue
        for k in label_cols[:-1] or label_cols:   # never invent the most specific label
            if not grid[r][k].strip() and grid[r - 1][k].strip():
                grid[r][k] = grid[r - 1][k]


def top_left_bbox(bbox, page_height: float):
    """Docling reports bottom-left-origin boxes (top > bottom); PyMuPDF uses top-left."""
    if bbox is None:
        return None
    l, t, r, b = bbox
    if t > b:   # bottom-left origin
        return (l, page_height - t, r, page_height - b)
    return (l, t, r, b)


def section_heading(page: pymupdf.Page, bbox) -> str | None:
    """Nearest bold line printed just above the table (within 60 pt)."""
    if not bbox:
        return None
    top = min(bbox[1], bbox[3])
    best, best_gap = None, 60.0
    for block in page.get_text("dict").get("blocks", []):
        for line in block.get("lines", []):
            spans = [sp for sp in line.get("spans", []) if sp.get("text", "").strip()]
            if not spans or not all(sp.get("flags", 0) & 16 for sp in spans):   # 16 = bold
                continue
            text = " ".join(" ".join(sp["text"] for sp in spans).split())
            gap = top - line["bbox"][3]
            if 0 <= gap < best_gap and 3 <= len(text) <= 90 and parse_value(text).kind == "text"                     and not RUNNING_HEADER.search(text):
                best, best_gap = text, gap
    return best


def footnotes_below(page: pymupdf.Page, bbox) -> list[tuple[str, str]]:
    if not bbox:
        return []
    bottom = max(bbox[1], bbox[3])
    out = []
    for b in page.get_text("blocks"):
        if b[1] >= bottom - 2 and b[1] - bottom < 140:
            for line in b[4].splitlines():
                m = FOOT_LINE.match(line)
                if m:
                    mk = m.group(1).strip()
                    out.append(("note" if mk[0].lower() == "n" else mk, " ".join(m.group(2).split())))
    return out


def build_table(t: Table, page: pymupdf.Page | None) -> Table:
    grid = to_grid(t)
    if not grid:
        return t
    hdr = t.header_rows
    lab = label_columns(grid, hdr)
    fill_down(grid, lab, hdr)
    heading = t.section_heading or (section_heading(page, t.bbox) if page is not None else None)
    rows = []
    for r in range(hdr, len(grid)):
        parts = [grid[r][k] for k in lab if grid[r][k].strip()]
        path = ([heading] if heading else []) + [MARKER.sub("", p).strip() for p in parts]
        dedup = [p for i, p in enumerate(path) if p and (i == 0 or norm_key(p) != norm_key(path[i - 1]))]
        if dedup:
            rows.append(Row(row=r, path=dedup, key=" > ".join(norm_key(p) for p in dedup)))
    notes = []
    if page is not None:
        found = footnotes_below(page, t.bbox)
        for marker, text in found:
            cells = [(r, k) for r in range(len(grid)) for k in range(len(grid[0]))
                     if (m := MARKER.search(grid[r][k])) and m.group(1) == marker]
            notes.append(Footnote(marker=marker, text=text, cells=cells))
    return t.model_copy(update={"label_cols": lab, "rows": rows, "footnotes": notes, "section_heading": heading})


def stitch(tables: list[Table]) -> list[Table]:
    """Mark tables that continue a table from the previous page."""
    out: list[Table] = []
    last_on_page: dict[int, Table] = {}
    for t in sorted(tables, key=lambda x: (x.page, (x.bbox or (0, 0, 0, 0))[1])):
        prev = last_on_page.get(t.page - 1)
        if prev is not None and prev.n_cols == t.n_cols and t.continued_from is None:
            g_prev, g_new = to_grid(prev), to_grid(t)
            same_header = prev.header_rows and g_new and [norm_key(x) for x in g_new[0]] == [norm_key(x) for x in g_prev[0]]
            if same_header or t.header_rows == 0:
                t = t.model_copy(update={"continued_from": prev.table_id,
                                         "section_heading": t.section_heading or prev.section_heading})
        out.append(t)
        last_on_page[t.page] = t
    return out


def canonicalise(doc: CanonicalDocument, pdf: Path | None) -> CanonicalDocument:
    built = []
    with (pymupdf.open(pdf) if pdf and pdf.exists() else _null()) as d:
        # start from the raw extraction every time so re-running is idempotent
        tables = [t.model_copy(update={"section_heading": None, "continued_from": None, "rows": [],
                                       "footnotes": [], "label_cols": []}) for t in doc.tables]
        if d is not None:
            tables = [t.model_copy(update={"bbox": top_left_bbox(t.bbox, d[t.page - 1].rect.height)})
                      if 0 < t.page <= len(d) else t for t in tables]
        tables = stitch(tables)
        for t in tables:
            page = d[t.page - 1] if d is not None and 0 < t.page <= len(d) else None
            built.append(build_table(t, page))
    return doc.model_copy(update={"tables": built})


class _null:
    def __enter__(self):
        return None

    def __exit__(self, *a):
        return False
