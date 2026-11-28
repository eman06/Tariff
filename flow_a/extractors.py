"""Table extractors that write the shared canonical schema.

T1  PyMuPDF  page.find_tables()
T2  Docling  DocumentConverter (TableFormer)
T3  T2 + vision-language fallback on pages flagged by text_quality (A3 week 2)
"""
from __future__ import annotations

import time
from pathlib import Path

import pymupdf

from common.schema import CanonicalDocument, Cell, Table
from flow_a.text_quality import page_info
from flow_a.value_parser import parse_value


def _clean(s) -> str:
    return " ".join(str(s or "").split())


def _with_values(cells: list[Cell]) -> list[Cell]:
    for c in cells:
        if not c.is_header and c.text:
            v = parse_value(c.text)
            if v.kind != "text":
                c.value = v
    return cells


def page_infos(path: Path):
    with pymupdf.open(path) as doc:
        return [page_info(p) for p in doc], len(doc)


def extract_pymupdf(path: Path, doc_id: str) -> CanonicalDocument:
    t0 = time.perf_counter()
    tables: list[Table] = []
    with pymupdf.open(path) as doc:
        n_pages = len(doc)
        for page in doc:
            try:
                found = page.find_tables()
            except Exception:  # malformed page: record nothing, keep going
                continue
            for k, tb in enumerate(found.tables):
                rows = tb.extract()
                hdr = 1 if getattr(tb, "header", None) and not tb.header.external else 0
                cells = [Cell(row=r, col=c, text=_clean(txt), is_header=r < hdr)
                         for r, row in enumerate(rows) for c, txt in enumerate(row) if txt is not None]
                tables.append(Table(table_id=f"{doc_id}:p{page.number + 1}:t{k}", page=page.number + 1,
                                    bbox=tuple(tb.bbox), n_rows=tb.row_count, n_cols=tb.col_count,
                                    header_rows=hdr, cells=_with_values(cells)))
    secs = time.perf_counter() - t0
    return CanonicalDocument(doc_id=doc_id, parser="pymupdf", parser_version=pymupdf.VersionBind,
                             n_pages=n_pages, tables=tables, seconds=round(secs, 3))


_DOCLING = None


def _docling_converter():
    global _DOCLING
    if _DOCLING is None:
        from docling.document_converter import DocumentConverter
        _DOCLING = DocumentConverter()
    return _DOCLING


def extract_docling(path: Path, doc_id: str) -> CanonicalDocument:
    import docling
    from importlib.metadata import version

    t0 = time.perf_counter()
    res = _docling_converter().convert(str(path))
    d = res.document
    tables: list[Table] = []
    per_page: dict[int, int] = {}
    for tb in d.tables:
        page = tb.prov[0].page_no if tb.prov else 0
        k = per_page.get(page, 0)
        per_page[page] = k + 1
        cells = []
        for tc in tb.data.table_cells:
            cells.append(Cell(row=tc.start_row_offset_idx, col=tc.start_col_offset_idx, text=_clean(tc.text),
                              row_span=max(1, tc.end_row_offset_idx - tc.start_row_offset_idx),
                              col_span=max(1, tc.end_col_offset_idx - tc.start_col_offset_idx),
                              is_header=bool(tc.column_header)))
        bbox = None
        if tb.prov:
            b = tb.prov[0].bbox
            pg = d.pages.get(page) if isinstance(getattr(d, "pages", None), dict) else None
            if pg is not None and getattr(pg, "size", None) is not None:
                b = b.to_top_left_origin(page_height=pg.size.height)
            bbox = (b.l, b.t, b.r, b.b)
        hdr = max([c.row + 1 for c in cells if c.is_header], default=0)
        tables.append(Table(table_id=f"{doc_id}:p{page}:t{k}", page=page, bbox=bbox,
                            n_rows=tb.data.num_rows, n_cols=tb.data.num_cols, header_rows=hdr,
                            cells=_with_values(cells)))
    secs = time.perf_counter() - t0
    n_pages = len(d.pages) if getattr(d, "pages", None) else 0
    return CanonicalDocument(doc_id=doc_id, parser="docling", parser_version=version("docling"),
                             n_pages=n_pages, tables=tables, seconds=round(secs, 3))
