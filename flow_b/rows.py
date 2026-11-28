"""Turn Flow A tables into logical tables of keyed rows.

Steps (proposal 13.5, first half of the cascade):
  1. section headings: the text line just above each table on its page (PyMuPDF does not set them);
  2. stitch tables continued across pages (same column count, header repeated or absent, no new heading);
  3. per row: copy spanning labels down, keep a context stack from enumerated label-only rows
     ("A." > "1." > "a)" > "i)"), and build the label path  section > service > sub-service > condition;
  4. split "(i) ... (ii) ..." sub-items into separate rows when label and value carry the same markers.

Everything here is deterministic code.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional

from common.schema import CanonicalDocument, ParsedValue, Table
from flow_a.value_parser import parse_value

ROOT = Path(__file__).resolve().parents[1]
CANON = ROOT / "data" / "canonical"
RAW = ROOT / "data" / "raw"

SEP = " › "

# keys of amount-range tables ("From", "To", "Up to") behave like labels, not values
_KEY_HEADER = re.compile(r"\b(from|to|upto|up to|range|slab|tenor|days?|months?|amount range|limit|facilit\w*|category|type|account)\b", re.I)
_ENUM = re.compile(r"^\s*(?:\(?([A-Z])[.)]|(\d{1,2}(?:\.\d{1,2})*)[.)]?(?=\s|[A-Za-z])|\(?([a-h])\)|\(?((?:x{0,3})(?:ix|iv|v?i{0,3}))\))\s*", re.I)
_SUBITEM = re.compile(r"(?:^|\s)\(?((?:x{0,3})(?:ix|iv|v?i{1,3})|[a-h])\)\s", re.I)
_BOILER = re.compile(r"(^gl account|^gl code|^(from\s+)?\d{1,2}(st|nd|rd|th)?\s+[a-z]+,?\s+\d{4}$|effective from|schedule of (bank |service )?charges|page \d+|www\.|copyright|excluding fed|the way forward)", re.I)


@dataclass
class Row:
    rid: str                      # "<table_id>:r<row>" (+ ".<k>" for split sub-items)
    table: str                    # logical table id
    page: int
    order: int                    # position inside the logical table
    path: list[str]               # section > service > sub-service > condition
    values: dict[str, str]        # column key -> raw text
    parsed: dict[str, ParsedValue] = field(default_factory=dict)
    kind: str = "charge"          # "charge" | "note"

    @property
    def key(self) -> str:
        return SEP.join(self.path)

    def text(self) -> str:
        vals = " | ".join(f"{k}: {v}" for k, v in self.values.items() if v)
        return f"{self.key} | {vals}" if vals else self.key


@dataclass
class LTable:
    tid: str                      # id of the first physical table
    doc: str
    parts: list[str]              # physical table ids (stitched)
    pages: list[int]
    heading: str
    columns: list[str]            # normalised column keys
    headers: list[str]            # header text per column
    label_cols: list[int]
    rows: list[Row]
    page_pos: float               # first page / n_pages

    def header_terms(self) -> set[str]:
        return {w for h in self.headers for w in norm(h).split() if len(w) > 2}


def norm(s: str) -> str:
    s = (s or "").lower().replace("\n", " ")
    s = re.sub(r"[^a-z0-9%]+", " ", s)
    return " ".join(s.split())


def strip_enum(s: str) -> str:
    """'5.a) Collection Agent Charges' -> 'Collection Agent Charges' (numbering shifts between versions)."""
    prev = None
    s = s.strip()
    while prev != s:
        prev = s
        s = _ENUM.sub("", s, count=1).strip(" -–:.")
    return s


def enum_level(s: str) -> Optional[int]:
    m = _ENUM.match(s or "")
    if not m or not m.group(0).strip():
        return None
    if m.group(1):
        return 0
    if m.group(2):
        return 1 + m.group(2).count(".")
    if m.group(3):
        return 3
    return 4


def _grid(t: Table) -> list[list[str]]:
    g = [["" for _ in range(t.n_cols)] for _ in range(t.n_rows)]
    for c in t.cells:
        if 0 <= c.row < t.n_rows and 0 <= c.col < t.n_cols:
            g[c.row][c.col] = " ".join((c.text or "").split())
    return g


def table_top(t: Table, page_h: float = 842.0) -> float:
    """Distance of the table's top edge from the top of the page. Docling bboxes use a bottom-left origin."""
    if not t.bbox:
        return 0.0
    y0, y1 = t.bbox[1], t.bbox[3]
    return page_h - y0 if y0 > y1 else y0


def page_heights(pdf: Path) -> dict[int, float]:
    if not pdf.exists():
        return {}
    import pymupdf
    return {i + 1: p.rect.height for i, p in enumerate(pymupdf.open(pdf))}


def page_headings(pdf: Path, tables: list[Table]) -> dict[str, str]:
    """Closest non-boilerplate text line above each table on its page (within 90 pt)."""
    out: dict[str, str] = {}
    if not pdf.exists():
        return out
    import pymupdf
    doc = pymupdf.open(pdf)
    heights = {i + 1: p.rect.height for i, p in enumerate(doc)}
    by_page: dict[int, list[Table]] = {}
    for t in tables:
        by_page.setdefault(t.page, []).append(t)
    for page, ts in by_page.items():
        if page - 1 >= doc.page_count:
            continue
        lines = []
        for b in doc[page - 1].get_text("dict")["blocks"]:
            for ln in b.get("lines", []):
                txt = " ".join("".join(s["text"] for s in ln["spans"]).split())
                if txt and not _BOILER.search(txt) and len(txt) < 140 and re.search(r"[A-Za-z]{3}", txt):
                    lines.append((ln["bbox"][1], ln["bbox"][3], txt))
        for t in ts:
            if not t.bbox:
                continue
            top = table_top(t, heights.get(page, 842.0))
            cands = [l for l in lines if top - 90 <= l[1] <= top + 2]
            if cands:
                out[t.table_id] = max(cands, key=lambda l: l[1])[2]
    return out


def _header(g: list[list[str]], n: int, ncols: int) -> list[str]:
    hdr = []
    for c in range(ncols):
        parts = [g[r][c] for r in range(n) if g[r][c]]
        hdr.append(" / ".join(parts))
    for c in range(1, ncols):            # spanning header cell: inherit from the left
        if not hdr[c] and hdr[c - 1] and n:
            hdr[c] = hdr[c - 1]
    return hdr


def _label_cols(g: list[list[str]], hdr: list[str], n_hdr: int, skip: set[int] = frozenset()) -> list[int]:
    body = g[n_hdr:]
    lab = []
    for c in range(len(hdr)):
        if c in skip:
            continue
        vals = [r[c] for r in body if r[c]]
        if not vals:
            continue
        valueish = sum(parse_value(v).kind != "text" for v in vals) / len(vals)
        if valueish < 0.4 or _KEY_HEADER.search(hdr[c] or ""):
            lab.append(c)
    if not lab:
        lab = [min(set(range(len(hdr))) - set(skip), default=0)]
    if len(lab) == len(hdr) - len(skip) and len(lab) > 1:   # all text: last column is the charge
        lab = lab[:-1]
    return lab


def _split_subitems(label: str, values: dict[str, str]) -> Optional[list[tuple[str, dict[str, str]]]]:
    lm = list(_SUBITEM.finditer(" " + label))
    if len(lm) < 2:
        return None
    for col, v in values.items():
        vm = list(_SUBITEM.finditer(" " + v))
        if len(vm) == len(lm):
            lab = [(" " + label)[a.start():b.start() if b else None].strip() for a, b in zip(lm, lm[1:] + [None])]
            val = [(" " + v)[a.start():b.start() if b else None].strip() for a, b in zip(vm, vm[1:] + [None])]
            head = (" " + label)[:lm[0].start()].strip()
            return [((head + " " + l).strip(), {**{k: "" for k in values}, col: x}) for l, x in zip(lab, val)]
    # no markers in the value, but exactly one amount per sub-item: "Rs. 500/- per document Rs. 1,000/- per document"
    for col, v in values.items():
        mm = list(_MONEY_START.finditer(v))
        if len(mm) == len(lm) and not _SUBITEM.search(" " + v):
            lab = [(" " + label)[a.start():b.start() if b else None].strip() for a, b in zip(lm, lm[1:] + [None])]
            val = [v[a.start():b.start() if b else None].strip() for a, b in zip(mm, mm[1:] + [None])]
            head = (" " + label)[:lm[0].start()].strip()
            return [((head + " " + l).strip(), {**{k: "" for k in values}, col: x}) for l, x in zip(lab, val)]
    return None


_MONEY_START = re.compile(r"(?:rs\.?|pkr|us\$|usd)\s*\d", re.I)


_CODE = re.compile(r"^(?:(?:pkr|pl|gl)?\s*\d{4,}\s*)+$|^page\s*\d+$", re.I)
_PAGE_REF = re.compile(r"^(?:page\s*)?\d{1,3}$", re.I)


def _valueish(text: str) -> bool:
    return bool(text) and parse_value(text).kind != "text"


def effective_header_rows(g: list[list[str]], n_hdr: int) -> int:
    """PyMuPDF sometimes calls the first data row a header, and misses a second header row
    under a spanning header ('Amount Range' / 'From' 'To')."""
    if n_hdr and g and (any(_valueish(x) for x in g[0]) or enum_level(g[0][0] or "") is not None):
        n_hdr = 0
    extra = 0
    while n_hdr and n_hdr + extra < len(g) and extra < 2:
        row = [x for x in g[n_hdr + extra] if x]
        if len(row) >= 2 and all(len(x) < 25 and not re.search(r"\d", x) for x in row):
            extra += 1
        else:
            break
    return n_hdr + extra


def code_cols(g: list[list[str]], n_hdr: int) -> set[int]:
    """GL account codes and 'Page 25' references are not part of the charge."""
    out = set()
    for c in range(len(g[0]) if g else 0):
        vals = [r[c] for r in g[n_hdr:] if r[c]]
        if vals and sum(bool(_CODE.match(v)) for v in vals) / len(vals) >= 0.6:
            out.add(c)
    return out


def is_index_table(g: list[list[str]], first_page: int, n_pages: int) -> bool:
    """Table of contents / summary-of-changes tables at the front point at pages; they are not tariffs."""
    if not g or first_page > max(3, 0.15 * n_pages):
        return False
    last = [r[-1] for r in g if r[-1]]
    if len(last) < 2:
        return False
    refs = [v for v in last if _PAGE_REF.match(v)]
    return len(refs) / len(last) >= 0.6 and all(int(re.sub(r"\D", "", v)) <= n_pages + 5 for v in refs)


def col_keys(hdr: list[str]) -> list[str]:
    cols = [norm(h) or f"c{i}" for i, h in enumerate(hdr)]
    seen: set[str] = set()
    for i, c in enumerate(cols):                 # duplicate header names -> suffix
        if c in seen:
            cols[i] = f"{c}#{i}"
        seen.add(cols[i])
    return cols


def build_rows(t_ids: list[str], grids: list[list[list[str]]], pages: list[int], n_hdrs: list[int],
               hdr: list[str], label_cols: list[int], heading: str, ltid: str,
               skip: set[int] = frozenset()) -> list[Row]:
    cols = col_keys(hdr)
    val_cols = [c for c in range(len(hdr)) if c not in label_cols and c not in skip]
    rows: list[Row] = []
    stack: list[tuple[int, str]] = []            # (level, label) context from label-only rows
    last_labels = ["" for _ in label_cols]
    order = 0
    for part, (tid, g, page) in enumerate(zip(t_ids, grids, pages)):
        for r in range(n_hdrs[part], len(g)):
            line = g[r]
            labels = [line[c] for c in label_cols]
            values = {cols[c]: line[c] for c in val_cols}
            has_val = any(values.values())
            if not any(labels) and not has_val:
                continue
            prev = rows[-1] if rows and rows[-1].kind == "charge" and rows[-1].rid.startswith(tid + ":") else None
            own_raw = " ".join(l for l in labels if l)
            # a multi-line cell broken into several rows: no label and plain-text value, or a label that
            # continues mid-sentence (starts lower-case, no enumerator) -> glue onto the previous row
            fragment = prev is not None and (
                (not own_raw and has_val and not any(_valueish(v) for v in values.values() if v))
                or (own_raw[:1].islower() and enum_level(own_raw) is None))
            if fragment:
                if own_raw:
                    prev.path[-1] = f"{prev.path[-1]} {own_raw}"
                for k, v in values.items():
                    if v:
                        prev.values[k] = f"{prev.values.get(k, '')} {v}".strip()
                continue
            if not has_val:
                text = " ".join(l for l in labels if l)
                if len(text) > 120:              # a note/footnote row: keep it, it can move or change
                    rows.append(Row(rid=f"{tid}:r{r}", table=ltid, page=page, order=order,
                                    path=[heading, "note"] if heading else ["note"], values={"note": text}, kind="note"))
                    order += 1
                    continue
                lvl = enum_level(text)
                lvl = 9 if lvl is None else lvl
                stack = [s for s in stack if s[0] < lvl] + [(lvl, text)]
                last_labels = ["" for _ in label_cols]
                continue
            # copy spanning labels down (merged cells come out empty)
            for i, l in enumerate(labels):
                if l:
                    last_labels[i] = l
                    for j in range(i + 1, len(labels)):
                        if not labels[j]:
                            last_labels[j] = ""
            labels = [l or last_labels[i] for i, l in enumerate(labels)]
            own = " — ".join(l for l in labels if l)
            lvl = enum_level(own)
            ctx = [s[1] for s in stack if lvl is None or s[0] < lvl]
            path = ([heading] if heading else []) + ctx + ([own] if own else [])
            parts = _split_subitems(own, values) if own else None
            if parts:
                for k, (lab, vals) in enumerate(parts):
                    rows.append(Row(rid=f"{tid}:r{r}.{k}", table=ltid, page=page, order=order,
                                    path=path[:-1] + [lab], values=vals))
                    order += 1
            else:
                rows.append(Row(rid=f"{tid}:r{r}", table=ltid, page=page, order=order, path=path, values=values))
                order += 1
    for row in rows:
        row.parsed = {k: parse_value(v) for k, v in row.values.items() if v}
    return rows


def load_doc(doc_id: str, parser: str = "pymupdf") -> Optional[CanonicalDocument]:
    f = CANON / f"{doc_id}.{parser}.json"
    if not f.exists():
        return None
    return CanonicalDocument.model_validate_json(f.read_text(encoding="utf-8"))


def logical_tables(doc: CanonicalDocument) -> list[LTable]:
    pdf = RAW / f"{doc.doc_id}.pdf"
    H = page_heights(pdf)
    top = lambda t: table_top(t, H.get(t.page, 842.0))
    tables = sorted(doc.tables, key=lambda t: (t.page, top(t)))
    heads = page_headings(pdf, tables)
    groups: list[list[Table]] = []
    for t in tables:
        g = groups[-1] if groups else None
        if g:
            prev = g[-1]
            first_on_page = t is min((x for x in tables if x.page == t.page), key=top)
            last_on_page = prev is max((x for x in tables if x.page == prev.page), key=top)
            same_hdr = (t.header_rows == 0 or _header(_grid(t), t.header_rows, t.n_cols)
                        == _header(_grid(prev), prev.header_rows, prev.n_cols))
            new_head = (t.section_heading or heads.get(t.table_id)) and \
                       (t.section_heading or heads.get(t.table_id)) != (g[0].section_heading or heads.get(g[0].table_id))
            near_top = not t.bbox or top(t) < 140
            if (t.page == prev.page + 1 and t.n_cols == prev.n_cols and first_on_page and last_on_page
                    and same_hdr and (not new_head or near_top)):
                g.append(t)
                t.continued_from = prev.table_id
                continue
        groups.append([t])
    out: list[LTable] = []
    last_heading = ""
    for g in groups:
        first = g[0]
        heading = first.section_heading or heads.get(first.table_id) or last_heading
        last_heading = heading
        grids = [_grid(t) for t in g]
        if is_index_table(grids[0], first.page, doc.n_pages):
            continue
        n_hdrs = [effective_header_rows(gr, t.header_rows) for gr, t in zip(grids, g)]
        n_hdr = n_hdrs[0]
        hdr = _header(grids[0], n_hdr, first.n_cols)
        skip = code_cols([r for gr in grids for r in gr], n_hdr)
        lab = _label_cols([r for gr in grids for r in gr], hdr, n_hdr, skip)
        rows = build_rows([t.table_id for t in g], grids, [t.page for t in g], n_hdrs,
                          hdr, lab, heading, first.table_id, skip)
        out.append(LTable(tid=first.table_id, doc=doc.doc_id, parts=[t.table_id for t in g], pages=[t.page for t in g],
                          heading=heading, columns=[c for i, c in enumerate(col_keys(hdr)) if i not in skip and i not in lab],
                          headers=[h for i, h in enumerate(hdr) if i not in skip and i not in lab],
                          label_cols=lab, rows=rows, page_pos=(first.page - 1) / max(doc.n_pages, 1)))
    out += text_tables(doc, {t.page for t in doc.tables})
    out.sort(key=lambda t: (t.pages[0], 1 if ":x" in t.tid else 0))
    return out


# ------------------------------------------------------------------ pages without detected tables
_VALUE_START = re.compile(r"(?:\b(?:rs\.?|pkr|usd|us\$|nil|free|waived|at actual|as per actual)(?![a-z])|\d+(?:\.\d+)?\s*%)", re.I)


def _page_lines(page) -> list[str]:
    """Physical text lines (spans at the same height joined left to right)."""
    spans = []
    for b in page.get_text("dict")["blocks"]:
        for ln in b.get("lines", []):
            for sp in ln["spans"]:
                t = " ".join(sp["text"].split())
                if t:
                    spans.append(((sp["bbox"][1] + sp["bbox"][3]) / 2, sp["bbox"][0], t))
    groups: list[list] = []                       # spans whose vertical centres are within 3 pt = one line
    for y, x, t in sorted(spans):
        if groups and abs(groups[-1][0] - y) <= 3:
            groups[-1][1].append((x, t))
        else:
            groups.append([y, [(x, t)]])
    return [" ".join(t for _, t in sorted(g[1])) for g in groups]


def text_tables(doc: CanonicalDocument, table_pages: set[int]) -> list[LTable]:
    """Schedules often lay charges out as 'label ... Rs. 2,000/- (Flat)' lines with no ruled table, which no
    extractor returns as a table (Meezan p6 Import charges). One logical table per such page, label | charge."""
    pdf = RAW / f"{doc.doc_id}.pdf"
    if not pdf.exists():
        return []
    import pymupdf
    d = pymupdf.open(pdf)
    ok_pages = {p.page for p in doc.pages if p.text_layer == "ok"} if doc.pages else set(range(1, d.page_count + 1))
    out = []
    for pno in range(3, d.page_count + 1):                 # skip cover and contents
        if pno in table_pages or pno not in ok_pages:
            continue
        lines = [l for l in _page_lines(d[pno - 1]) if not _BOILER.search(l) and re.search(r"[A-Za-z]{2}", l)]
        grid = []
        for l in lines:
            m = _VALUE_START.search(l)
            if m and m.start() > 3:
                grid.append([l[:m.start()].strip(" .:-"), l[m.start():].strip()])
            elif m and m.start() <= 3 and grid:
                grid.append(["", l])                        # value continues on its own line
            elif grid and grid[-1][1] and enum_level(l) is None and not re.match(r"^[A-Z]\s*[-–.]\s+\w", l):
                grid[-1][0] = f"{grid[-1][0]} {l}"           # wrapped label of the charge line above
            else:
                grid.append([l, ""])
        if sum(1 for r in grid if r[1]) < 3:
            continue
        tid = f"{doc.doc_id}:p{pno}:x0"
        heading = next((r[0] for r in grid if r[0] and not r[1] and re.match(r"^[A-Z]\s*[-–.]\s+\w", r[0])), "")
        rows = build_rows([tid], [grid], [pno], [0], ["", "charge"], [0], heading, tid)
        if rows:
            out.append(LTable(tid=tid, doc=doc.doc_id, parts=[tid], pages=[pno], heading=heading, columns=["charge"],
                              headers=["charge"], label_cols=[0], rows=rows, page_pos=(pno - 1) / max(doc.n_pages, 1)))
    return out
