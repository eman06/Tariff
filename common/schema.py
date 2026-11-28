"""Shared data contract between the three flows (schema v1, frozen for A3).

Flow A (ingest) writes CanonicalDocument JSON to data/canonical/.
Flow B (diff) reads it and writes change records.
Flow C (QA) reads both.

Change this file only by agreement of all three members; bump SCHEMA_VERSION.
"""
from __future__ import annotations

from typing import Literal, Optional

from pydantic import BaseModel, Field

SCHEMA_VERSION = "1.0"

Period = Literal[
    "per_annum", "per_half_year", "per_quarter", "per_month", "per_day",
    "per_transaction", "per_session", "per_person", "per_bill", "per_leaf",
    "per_page", "per_instance", "flat",
]
ValueKind = Literal["amount", "rate", "rate_with_bounds", "nil", "free", "at_actual", "text"]


class ParsedValue(BaseModel):
    """A charge string turned into numbers. Produced by deterministic code only."""
    raw: str
    kind: ValueKind
    amount: Optional[float] = None          # main amount, in `currency`
    currency: Optional[str] = None          # "PKR", "USD", ...
    rate_pct: Optional[float] = None        # 0.18 means 0.18 %
    minimum: Optional[float] = None
    maximum: Optional[float] = None
    rule: Optional[Literal["higher", "lower"]] = None  # "whichever is higher/lower"
    period: Optional[Period] = None
    unit_note: Optional[str] = None         # e.g. "per 500 grams"


class Cell(BaseModel):
    row: int
    col: int
    text: str
    row_span: int = 1
    col_span: int = 1
    is_header: bool = False
    bbox: Optional[tuple[float, float, float, float]] = None
    value: Optional[ParsedValue] = None


class Table(BaseModel):
    table_id: str                            # "<doc_id>:p<page>:t<k>"
    page: int                                # 1-based
    bbox: Optional[tuple[float, float, float, float]] = None
    n_rows: int
    n_cols: int
    header_rows: int = 0
    cells: list[Cell]
    section_heading: Optional[str] = None
    continued_from: Optional[str] = None     # set by the stitcher
    confidence: Optional[float] = None


class PageInfo(BaseModel):
    page: int
    n_chars: int
    n_images: int
    bad_char_ratio: float                    # share of U+FFFD / control / private-use chars
    gibberish_ratio: float                   # share of alphabetic tokens that look non-word
    duplicate_line_ratio: float              # OCR layers often repeat lines
    image_coverage: float = 0.0              # share of the page area covered by raster images
    text_layer: Literal["ok", "scanned_ocr", "ocr_noisy", "empty"]
    needs_vlm: bool


class CanonicalDocument(BaseModel):
    schema_version: str = SCHEMA_VERSION
    doc_id: str
    parser: Literal["pymupdf", "docling", "docling_vlm", "gold"]
    parser_version: str
    n_pages: int
    pages: list[PageInfo] = Field(default_factory=list)
    tables: list[Table] = Field(default_factory=list)
    seconds: float = 0.0
