"""Generate draft QA questions (qa_test.json, qa_dev.json) from extracted tables, by deterministic code.

    python -m flow_a.run_extraction --parsers pymupdf      # data/canonical/*.pymupdf.json first
    python -m flow_c.questions.build

Cells come from flow_c.index.build_cells("canonical"), so every gold cell id is an id the retriever indexes.
A cell is matched across two consecutive versions of a family by (normalised label path, column) and only when
that key occurs exactly once in each version. Values are compared with parse_value, never as strings:

    text_visible    the matched cell's parsed charge differs (amount, rate, minimum, maximum, rule, period, unit)
    control         the cell text is identical, or differs only in formatting ("Rs." / "PKR", "/-", commas)
    structure_only  the cell text is the same but the change shows only in structure: the row label's condition
                    changed, a footnote on the cell changed, the column header changed, the row was split, or a
                    new row was added under a service that exists in both versions

The two Bank Alfalah addenda (1 Feb and 17 Mar 2025) and Meezan's list of changes for Jan-Jun 2027 give
date-sensitive questions with their own "existing" and "revised" columns. Every item is a draft: a member must
check it against the PDF (flow_c/questions/README.md). summary.json records the counts actually generated.
"""
from __future__ import annotations

import json
import random
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Optional

from common.schema import CanonicalDocument, ParsedValue
from flow_a.value_parser import parse_value
from flow_c.contracts import CellDoc, Interval, QAQuestion

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).parent
CANON = ROOT / "data" / "canonical"
MANIFEST = ROOT / "corpus" / "manifest.json"

TODAY = date(2026, 11, 28)
SEED = 4009
ANNOTATOR = "auto-generated from extracted tables, unchecked"
DEV_PAIRS = {"alfalah_2025h1__2025h2"}          # Flow B's dev pair; everything else is test
PER_TYPE = 50
DEV_N = 30
NATURAL_SHARE = 0.3
MAX_PER_FACT = 2                                 # questions drawn from one changed cell, at most
TEMPLATES = ("fee_on_date", "fee_no_date", "what_changed", "went_up", "condition_applies")

_ENUM = re.compile(r"^\s*(?:\(?([A-Z])[.)]|(\d{1,2}(?:\.\d{1,2})*)[.)]?(?=\s|[A-Za-z])|\(?([a-h])\)|"
                   r"\(?((?:x{0,3})(?:ix|iv|v?i{0,3}))\))\s*", re.I)
_MONEY = re.compile(r"(rs\.?|pkr|usd|us\$)\s*\d", re.I)
_NOISE_LABEL = re.compile(r"^(page \d+|s\.? ?no|segment name|description)$", re.I)
_FIELDS = ("amount", "rate_pct", "minimum", "maximum", "rule", "unit_note")


# ------------------------------------------------------------------ manifest
@dataclass
class Doc:
    id: str
    bank: str
    family: str
    kind: str
    status: str
    start: date
    end: date


def load_docs() -> dict[str, Doc]:
    out = {}
    for d in json.loads(MANIFEST.read_text(encoding="utf-8"))["documents"]:
        if not d.get("period") or d.get("status") == "withdrawn":
            continue
        s, e = (date.fromisoformat(x) for x in d["period"].split("/"))
        out[d["id"]] = Doc(d["id"], d["bank"], d["family"], d["kind"], d["status"], s, e)
    return out


def period_name(d: Doc) -> str:
    return f"{d.start:%b}–{d.end:%b %Y}" if d.start.year == d.end.year else f"{d.start:%b %Y}–{d.end:%b %Y}"


def long_date(d: date) -> str:
    return f"{d.day} {d:%B %Y}"


# ------------------------------------------------------------------ cells
def norm(s: str) -> str:
    return " ".join(re.sub(r"[^a-z0-9%]+", " ", (s or "").lower()).split())


def strip_enum(s: str) -> str:
    prev, s = None, (s or "").strip()
    while prev != s:
        prev = s
        s = _ENUM.sub("", s, count=1).strip(" -–:.")
    return s


@dataclass
class Cell:
    doc: CellDoc
    key: str                                  # normalised label path without numbering
    col: str                                  # normalised header, or "#<n>" (n-th value column) without one
    footnotes: tuple[str, ...] = ()

    @property
    def id(self) -> str:
        return self.doc.cell_id

    @property
    def text(self) -> str:
        return self.doc.value_text

    @property
    def row_id(self) -> str:
        return self.id.rsplit(":c", 1)[0]

    @property
    def labels(self) -> list[str]:
        return [strip_enum(p) for p in self.doc.row_path if strip_enum(p) and not _NOISE_LABEL.match(strip_enum(p))]


def _footnotes(doc_id: str) -> dict[tuple[str, int, int], tuple[str, ...]]:
    """Footnote texts attached to each (table, row, col) by flow_a.canonical."""
    f = CANON / f"{doc_id}.pymupdf.json"
    out: dict[tuple[str, int, int], list[str]] = defaultdict(list)
    if f.exists():
        for t in CanonicalDocument.model_validate_json(f.read_text(encoding="utf-8")).tables:
            for fn in t.footnotes:
                for r, k in fn.cells:
                    out[(t.table_id, r, k)].append(norm(fn.text))
    return {k: tuple(sorted(v)) for k, v in out.items()}


def load_cells() -> dict[str, list[Cell]]:
    from flow_c.index import build_cells          # owned by the retrieval module; ids must match its index
    raw = build_cells("canonical")
    by_doc: dict[str, list[CellDoc]] = defaultdict(list)
    for c in raw:
        by_doc[c.doc_id].append(c)
    out = {}
    for doc_id, cells in by_doc.items():
        notes = _footnotes(doc_id)
        cols_by_table: dict[str, list[int]] = defaultdict(list)
        for c in cells:
            k = int(c.cell_id.rsplit(":c", 1)[1])
            if k not in cols_by_table[c.table_id]:
                cols_by_table[c.table_id].append(k)
        res = []
        for c in cells:
            r, k = (int(x) for x in re.search(r":r(\d+):c(\d+)$", c.cell_id).groups())
            col = norm(c.column) or f"#{sorted(cols_by_table[c.table_id]).index(k)}"
            key = " > ".join(norm(strip_enum(p)) for p in c.row_path if norm(strip_enum(p)))
            res.append(Cell(c, key, col, notes.get((c.table_id, r, k), ())))
        out[doc_id] = res
    return out


def unique(cells: list[Cell]) -> dict[tuple[str, str], Cell]:
    n = Counter((c.key, c.col) for c in cells)
    return {(c.key, c.col): c for c in cells if c.key and n[(c.key, c.col)] == 1}


def is_charge(text: str) -> bool:
    """A clean single charge a question can be asked about (not a glued row, a serial number or a note)."""
    if not text or len(text) > 160 or len(_MONEY.findall(text)) > 2 or text.count("%") > 2:
        return False
    v = parse_value(text)
    if v.kind in ("free", "nil"):
        return True
    if v.kind == "text":
        return False
    return bool(v.currency or v.rate_pct is not None or (v.amount or 0) >= 100 or v.minimum or v.maximum)


def same_charge(a: ParsedValue, b: ParsedValue) -> bool:
    zero = {"free", "nil"}
    if a.kind in zero or b.kind in zero:
        return a.kind in zero and b.kind in zero
    if a.kind != b.kind or any(getattr(a, f) != getattr(b, f) for f in _FIELDS):
        return False
    if a.currency and b.currency and a.currency != b.currency:
        return False
    return not (a.period and b.period and a.period != b.period)


def format_only(a: str, b: str) -> bool:
    drop = {"rs", "pkr", "flat"}
    toks = lambda s: [t for t in norm(s.replace(",", "").replace("/-", " ")).split() if t not in drop]
    return toks(a) == toks(b)


def good_label(c: Cell) -> bool:
    ls = c.labels
    # a leaf with no words is the key of an amount-range table ("92,500,001"), not a service
    return (bool(ls) and len(ls[-1]) <= 90 and sum(len(x) for x in ls[-2:]) <= 150
            and bool(re.search(r"[a-z]{3}", ls[-1].lower())) and c.col not in ("to", "from", "up to"))


# ------------------------------------------------------------------ facts
@dataclass
class Fact:
    qtype: str                                # structure_only | text_visible | control
    subtype: str
    pair: str
    family: str
    old_doc: Optional[str]
    new_doc: str
    new: Cell
    old: Optional[Cell] = None
    old_text: Optional[str] = None            # value before the change (when known)
    old_cells: list[str] = field(default_factory=list)   # cells that state the old value in a document in force then
    new_cells: list[str] = field(default_factory=list)
    old_date: Optional[date] = None           # a date governed by the old version (None: no old-date question)
    new_date: Optional[date] = None
    new_version: Optional[str] = None         # document in force on new_date (default new_doc)
    service: Optional[str] = None             # how the question names the charge (default: from the label path)

    @property
    def changed(self) -> bool:
        return self.qtype != "control"


def _mid(d: Doc) -> date:
    m = d.start.month + 1
    return date(d.start.year + (m > 12), (m - 1) % 12 + 1, 15)


def _old_date(old: Doc, docs: dict[str, Doc]) -> date:
    """Mid second month of the old version, but before any addendum that patches it."""
    patches = [d.start for d in docs.values() if d.family == old.family and d.kind == "addendum"
               and old.start <= d.start <= old.end]
    return min([_mid(old)] + [p - timedelta(days=12) for p in patches])


def base_pairs(docs: dict[str, Doc], cells: dict[str, list[Cell]]) -> list[tuple[Doc, Doc]]:
    fams = defaultdict(list)
    for d in docs.values():
        if d.kind == "base" and cells.get(d.id):
            fams[d.family].append(d)
    out = []
    for vs in fams.values():
        vs.sort(key=lambda d: d.start)
        out += [(a, b) for a, b in zip(vs, vs[1:]) if (b.start - a.end).days == 1]
    return out


def pair_id(a: str, b: str) -> str:
    return f"{a}__{b.split('_', 1)[1]}"


def pair_facts(old: Doc, new: Doc, docs: dict[str, Doc], cells: dict[str, list[Cell]]) -> list[Fact]:
    pid = pair_id(old.id, new.id)
    A, B = cells[old.id], cells[new.id]
    ua, ub = unique(A), unique(B)
    od, nd = _old_date(old, docs), _mid(new)
    base = dict(pair=pid, family=old.family, old_doc=old.id, new_doc=new.id, old_date=od, new_date=nd)
    facts = []
    for k in sorted(set(ua) & set(ub)):
        a, b = ua[k], ub[k]
        if not (is_charge(a.text) and is_charge(b.text) and good_label(b)):
            continue
        same_text = norm(a.text) == norm(b.text)
        if same_text and a.footnotes != b.footnotes and (a.footnotes or b.footnotes):
            facts.append(Fact("structure_only", "footnote_changed", new=b, old=a, old_text=a.text,
                              old_cells=[a.id], new_cells=[b.id], **base))
        elif same_text or format_only(a.text, b.text):
            facts.append(Fact("control", "identical" if same_text else "format_only", new=b, old=a,
                              old_text=a.text, old_cells=[a.id], new_cells=[b.id], **base))
        elif not same_charge(parse_value(a.text), parse_value(b.text)):
            facts.append(Fact("text_visible", "value_changed", new=b, old=a, old_text=a.text,
                              old_cells=[a.id], new_cells=[b.id], **base))
    facts += structure_facts(A, B, ua, ub, base)
    return facts


def _digits(s: str) -> str:
    return re.sub(r"\d[\d,.]*", "#", s)


def structure_facts(A: list[Cell], B: list[Cell], ua: dict, ub: dict, base: dict) -> list[Fact]:
    out = []
    keys_a, keys_b = {c.key for c in A}, {c.key for c in B}
    parent = lambda k: k.rsplit(" > ", 1)[0] if " > " in k else ""
    leaf = lambda k: k.rsplit(" > ", 1)[-1]
    only_a = {k: c for k, c in ua.items() if k[0] not in keys_b}
    only_b = {k: c for k, c in ub.items() if k[0] not in keys_a}

    # 1. the row label's condition changed (numbers in the label), the charge text did not
    by_shape_a = defaultdict(list)
    for (key, col), c in only_a.items():
        by_shape_a[(parent(key), _digits(leaf(key)), col, norm(c.text))].append(c)
    by_shape_b = defaultdict(list)
    for (key, col), c in only_b.items():
        by_shape_b[(parent(key), _digits(leaf(key)), col, norm(c.text))].append(c)
    for shape, bs in sorted(by_shape_b.items()):
        as_ = by_shape_a.get(shape, [])
        if len(bs) == 1 and len(as_) == 1 and "#" in shape[1] and is_charge(bs[0].text) and good_label(bs[0]):
            out.append(Fact("structure_only", "label_condition_changed", new=bs[0], old=as_[0],
                            old_text=as_[0].text, old_cells=[as_[0].id], new_cells=[bs[0].id], **base))

    # 2. same row, same charge text, different real column header
    rows_a, rows_b = defaultdict(list), defaultdict(list)
    for c in A:
        rows_a[c.key].append(c)
    for c in B:
        rows_b[c.key].append(c)
    value_words = {"nil", "free", "na", "rs", "pkr", "flat", "per", "or"}
    real = lambda h: (not h.startswith("#") and len(h) >= 4 and parse_value(h).kind == "text" and not re.search(r"\d", h)
                      and not set(h.split()) & value_words)
    for key in sorted(set(rows_a) & set(rows_b)):
        ra, rb = rows_a[key], rows_b[key]
        if not key or len(ra) != len(rb) or len({c.row_id for c in ra}) != 1 or len({c.row_id for c in rb}) != 1:
            continue
        for a, b in zip(ra, rb):
            if (a.col != b.col and real(a.col) and real(b.col) and norm(a.text) == norm(b.text)
                    and is_charge(b.text) and good_label(b) and not format_only(a.col, b.col)):
                out.append(Fact("structure_only", "column_header_changed", new=b, old=a, old_text=a.text,
                                old_cells=[a.id], new_cells=[b.id], **base))

    # 3. a row split into sub-rows, 4. a row added under a service present in both versions
    for key_a in sorted({k for k, _ in only_a}):
        kids = sorted({c.key for c in B if c.key.startswith(key_a + " > ")})
        if len(kids) >= 2:
            olds = [c for (k, _), c in only_a.items() if k == key_a]
            news = [c for c in B if c.key in kids and is_charge(c.text) and good_label(c)]
            if len(olds) == 1 and is_charge(olds[0].text) and news:
                for nc in news[:2]:
                    out.append(Fact("structure_only", "row_split", new=nc, old=olds[0], old_text=olds[0].text,
                                    old_cells=[olds[0].id], new_cells=[nc.id], **base))
    parents_both = {parent(k) for k, _ in set(ua) & set(ub) if parent(k)}
    for (key, col), c in sorted(only_b.items()):
        p = parent(key)
        if p in parents_both and is_charge(c.text) and good_label(c) and len(leaf(key)) <= 60:
            siblings = [leaf(k) for k in keys_a if parent(k) == p]
            moved = any(leaf(k) == leaf(key) for k in keys_a)    # same row elsewhere in the old version
            if siblings and not moved and all(_ratio(leaf(key), s) < 0.8 for s in siblings):
                out.append(Fact("structure_only", "row_added_under_existing_service", new=c, new_cells=[c.id], **base))
    return out


def _ratio(a: str, b: str) -> float:
    from difflib import SequenceMatcher
    return SequenceMatcher(None, a, b).ratio()


def addendum_facts(docs: dict[str, Doc], cells: dict[str, list[Cell]]) -> list[Fact]:
    """Addenda print 'existing' and 'proposed' columns. Before the addendum the base governs: the old-date
    question is kept only when the base has a cell for the row that states the same amount."""
    out = []
    for add in sorted((d for d in docs.values() if d.kind == "addendum" and cells.get(d.id)), key=lambda d: d.start):
        base = next((d for d in docs.values() if d.family == add.family and d.kind == "base"
                     and d.start <= add.start <= d.end), None)
        if base is None:
            continue
        rows = defaultdict(list)
        for c in cells[add.id]:
            rows[c.row_id].append(c)
        for rid, cs in rows.items():
            old = next((c for c in cs if re.search(r"existing|approved", c.col)), None)
            new = next((c for c in cs if re.search(r"proposed|revised", c.col)), None)
            if not old or not new or not is_charge(new.text) or not new.labels:
                continue
            ov, nv = parse_value(old.text), parse_value(new.text)
            qtype = "control" if norm(old.text) == norm(new.text) else "text_visible" if not same_charge(ov, nv) else None
            if qtype is None:
                continue
            base_cell = _base_cell_stating(cells.get(base.id, []), new.labels, ov)
            slab = re.match(r"(.+?)\s*-\s*fee\b", new.text, re.I)
            service = describe(new, with_column=False) + (f", {slab.group(1)}" if slab else "")
            out.append(Fact(qtype, "addendum", pair=f"{base.id}__{add.id[len(base.id) + 1:]}", family=add.family,
                            service=service,
                            old_doc=base.id, new_doc=add.id, new=new, old_text=old.text,
                            old_cells=[base_cell.id] if base_cell else [], new_cells=[new.id],
                            old_date=(add.start - timedelta(days=12)) if base_cell else None,
                            new_date=add.start + timedelta(days=19)))
    return out


def _base_cell_stating(base: list[Cell], labels: list[str], value: ParsedValue) -> Optional[Cell]:
    """The base cell whose label contains the addendum's service and whose text contains the old amount."""
    service = next((norm(x) for x in reversed(labels) if len(norm(x)) > 12), None)
    if not service or value.amount is None:
        return None
    amount = f"{value.amount:,.0f}" if value.amount >= 1000 else f"{value.amount:g}"
    hits = [c for c in base if service in norm(" ".join(c.doc.row_path))
            and re.search(rf"(?<![\d,]){re.escape(amount)}(?![\d,])", c.text)]
    return hits[0] if len(hits) == 1 else None


def _col_of(c: Cell) -> tuple[str, int]:
    return c.doc.table_id, int(c.id.rsplit(":c", 1)[1])


def _role_columns(cells: list[Cell]) -> dict[tuple[str, int], str]:
    """Which column holds the existing / revised charge: from the header, or from a column-title row that the
    extractor left in the body ("Existing Charges | Revised Charges")."""
    out = {}
    for c in cells:
        for role in ("existing", "revised"):
            if role in c.col or norm(c.text) == f"{role} charges":
                out[_col_of(c)] = role
    return out


def changes_list_facts(docs: dict[str, Doc], cells: dict[str, list[Cell]], taken: set[str]) -> list[Fact]:
    """A published old/new list for an upcoming version (Meezan, Jan-Jun 2027). The revised value applies from
    the list's start date; the new base version is the document in force then."""
    out = []
    for cl in (d for d in docs.values() if d.kind == "changes_list" and cells.get(d.id)):
        prev = max((d for d in docs.values() if d.family == cl.family and d.kind == "base" and d.end < cl.start),
                   key=lambda d: d.end, default=None)
        nxt = next((d for d in docs.values() if d.family == cl.family and d.kind == "base" and d.start == cl.start), None)
        if prev is None:
            continue
        rows = defaultdict(list)
        for c in cells[cl.id]:
            rows[c.row_id].append(c)
        role = _role_columns(cells[cl.id])
        for rid, cs in sorted(rows.items()):
            old = next((c for c in cs if role.get(_col_of(c)) == "existing"), None)
            new = next((c for c in cs if role.get(_col_of(c)) == "revised"), None)
            if not old or not new or not new.labels or not is_charge(new.text) or not good_label(new):
                continue
            label, amount = norm(" ".join(new.labels)), parse_value(new.text).amount
            if any(leaf in label and amount == a for leaf, a in taken):
                continue                          # already asked from the matched base versions
            if same_charge(parse_value(old.text), parse_value(new.text)) and norm(old.text) != norm(new.text):
                continue
            out.append(Fact("text_visible" if norm(old.text) != norm(new.text) else "control", "changes_list",
                            pair=pair_id(prev.id, nxt.id if nxt else cl.id), family=cl.family, old_doc=prev.id,
                            new_doc=cl.id, new=new, old_text=old.text, new_cells=[new.id],
                            new_date=_mid(cl), new_version=cl.id))
    return out


# ------------------------------------------------------------------ questions
def describe(c: Cell, with_column: bool = True) -> str:
    ls = c.labels
    s = ls[-1]
    if len(ls) >= 2 and len(ls[-2]) <= 60 and norm(ls[-2]) not in norm(s):
        s = f"{s} ({ls[-2]})"
    if with_column and not c.col.startswith("#") and len(c.col) <= 40 and c.col not in norm(s):
        s = f"{s}, {c.doc.column.strip(' *')}"
    return s


def _went_up(f: Fact) -> Optional[bool]:
    if f.old_text is None:
        return None
    a, b = parse_value(f.old_text), parse_value(f.new.text)
    num = lambda v: 0.0 if v.kind in ("free", "nil") else next(
        (getattr(v, x) for x in ("amount", "rate_pct", "minimum", "maximum") if getattr(v, x) is not None), None)
    x, y = num(a), num(b)
    if x is None or y is None or (a.kind != b.kind and {a.kind, b.kind} - {"free", "nil", "amount"}):
        return None
    if a.period and b.period and a.period != b.period:
        return None
    return y > x


def candidates(f: Fact, docs: dict[str, Doc]) -> list[dict]:
    """Every question the fact supports, one dict per template (and date choice)."""
    bank = docs[f.new_doc].bank
    svc = f.service or describe(f.new)
    new_doc = docs[f.new_doc]
    old_doc = docs[f.old_doc] if f.old_doc else None
    nv = f.new_version or f.new_doc
    out = []

    def add(template, plain, natural, interval, value, version, cells, **kw):
        out.append(dict(template=template, plain=plain, natural=natural, interval=interval, value=value,
                        version=version, cells=cells, **kw))

    tense = lambda d: ("What will", "be") if d > TODAY else ("What was", "") if d < TODAY else ("What is", "")
    if f.new_date:
        w, be = tense(f.new_date)
        dd = long_date(f.new_date)
        add("fee_on_date", f"{w} the charge for {svc} at {bank}{' ' + be if be else ''} on {dd}?",
            f"How much {'will' if f.new_date > TODAY else 'did'} {bank} charge for {svc} on {dd}?",
            Interval(start=f.new_date, end=f.new_date, expression=dd), f.new.text, nv, f.new_cells)
    if f.old_date and f.old_cells and f.old_text:
        dd = long_date(f.old_date)
        add("fee_on_date", f"What was the charge for {svc} at {bank} on {dd}?",
            f"If I had used {svc} at {bank} on {dd}, what would it have cost?",
            Interval(start=f.old_date, end=f.old_date, expression=dd), f.old_text, f.old_doc, f.old_cells)
    if f.subtype != "addendum" and f.new_version is None:
        undated = lambda d: Interval(start=d, end=d, assumed_today=True, note="No date in the question; answered as of today.")
        plain, natural = f"What is the charge for {svc} at {bank}?", f"How much does {bank} charge for {svc}?"
        if TODAY < new_doc.start:            # new version is upcoming: today the old one still governs
            if f.old_cells and f.old_text:
                add("fee_no_date", plain, natural, undated(TODAY), f.old_text, f.old_doc, f.old_cells, today=TODAY)
        else:                                # asked while the new version is in force
            today = TODAY if TODAY <= new_doc.end else _mid(new_doc) + timedelta(days=30)
            add("fee_no_date", plain, natural, undated(today), f.new.text, f.new_doc, f.new_cells, today=today)
    if old_doc is not None and f.old_text is not None:
        span = Interval(start=old_doc.start, end=new_doc.end,
                        expression=f"between {period_name(old_doc)} and {period_name(new_doc)}")
        if f.subtype == "addendum":
            span = Interval(start=old_doc.start, end=new_doc.end, expression=f"before and after {long_date(new_doc.start)}")
        when_old, when_new = (period_name(old_doc), period_name(new_doc)) if f.subtype != "addendum" else (
            f"before {long_date(new_doc.start)}", f"from {long_date(new_doc.start)}")
        at_old, at_new = (f"in {when_old}", f"in {when_new}") if f.subtype != "addendum" else (when_old, when_new)
        both = f.old_cells + f.new_cells
        add("what_changed", f"Did the charge for {svc} at {bank} change between {when_old} and {when_new}?",
            f"Has {bank} changed what it charges for {svc} since {when_old}?", span, f.new.text, nv, both)
        up = _went_up(f)
        if f.qtype == "control" or (f.qtype == "text_visible" and up):
            add("went_up", f"Did the charge for {svc} at {bank} go up from {when_old} to {when_new}?",
                f"Is {svc} at {bank} more expensive {at_new} than {at_old}?", span, f.new.text, nv, both)
        old_free = parse_value(f.old_text).kind in ("free", "nil") and "applicable" not in f.old_text.lower()
        if old_free or f.subtype in ("label_condition_changed", "footnote_changed", "column_header_changed"):
            in_new = Interval(start=new_doc.start, end=new_doc.end, expression=f"in {period_name(new_doc)}")
            if old_free:
                add("condition_applies", f"Is {svc} at {bank} still free of charge {at_new}?",
                    f"Can I still get {svc} at {bank} without paying {at_new}?", in_new, f.new.text, nv, both)
            else:
                add("condition_applies", f"Do the same terms for {svc} at {bank} still apply {at_new}?",
                    f"Are the conditions for {svc} at {bank} {at_new} the same as {at_old}?", in_new,
                    f.new.text, nv, both)
    elif f.subtype == "row_added_under_existing_service":
        p = docs[f.old_doc] if f.old_doc else new_doc
        span = Interval(start=p.start, end=new_doc.end, expression=f"between {period_name(p)} and {period_name(new_doc)}")
        add("what_changed", f"Did {bank} introduce a separate charge for {svc} between {period_name(p)} and {period_name(new_doc)}?",
            f"Is {svc} at {bank} a new charge in {period_name(new_doc)}?", span, f.new.text, f.new_doc, f.new_cells)
    return out


def to_question(f: Fact, c: dict, split: str, n: int, natural: bool) -> QAQuestion:
    return QAQuestion(qid=f"{split}:{f.pair}:{n:03d}", split=split, qtype=f.qtype, template=c["template"],
                      question=c["natural"] if natural else c["plain"], family=f.family, today=c.get("today", TODAY),
                      gold_interval=c["interval"], gold_value_text=c["value"], gold_version=c["version"],
                      gold_cells=list(dict.fromkeys(c["cells"])), gold_changed=f.changed,
                      rewritten_by_hand=False, draft=True, annotator=ANNOTATOR)


def pick(facts: list[Fact], docs: dict[str, Doc], target: int, rng: random.Random) -> list[tuple[Fact, dict]]:
    """Round 1: one question per fact, rotating templates; later rounds add another template per fact
    (at most MAX_PER_FACT) only while the target is not reached."""
    facts = facts[:]
    rng.shuffle(facts)
    cands = {id(f): candidates(f, docs) for f in facts}
    used: dict[int, set] = defaultdict(set)
    chosen: list[tuple[Fact, dict]] = []
    tcount = Counter()
    for _ in range(MAX_PER_FACT):
        for f in facts:
            if len(chosen) >= target:
                return chosen
            opts = [c for c in cands[id(f)] if (c["template"], c["version"]) not in used[id(f)]
                    and c["template"] not in {t for t, _ in used[id(f)]}]
            if not opts:
                continue
            c = min(opts, key=lambda c: (tcount[c["template"]], rng.random()))
            used[id(f)].add((c["template"], c["version"]))
            tcount[c["template"]] += 1
            chosen.append((f, c))
    return chosen


def build() -> dict:
    docs = load_docs()
    cells = load_cells()
    facts: list[Fact] = []
    for old, new in base_pairs(docs, cells):
        facts += pair_facts(old, new, docs, cells)
    facts += addendum_facts(docs, cells)
    taken = {(norm(f.new.labels[-1]), parse_value(f.new.text).amount) for f in facts if f.changed}
    facts += changes_list_facts(docs, cells, taken)
    # dev cells never reappear in test questions (the addenda patch the dev pair's old version)
    dev_cells = {c for f in facts if f.pair in DEV_PAIRS for c in f.old_cells + f.new_cells}
    rng = random.Random(SEED)
    out, summary = {}, {"seed": SEED, "today": TODAY.isoformat(), "facts": {}, "questions": {}}
    for split in ("dev", "test"):
        pool = [f for f in facts if (f.pair in DEV_PAIRS) == (split == "dev")]
        if split == "test":
            pool = [f for f in pool if not (set(f.old_cells + f.new_cells) & dev_cells)]
        summary["facts"][split] = {f"{q}/{s}": n for (q, s), n in sorted(Counter((f.qtype, f.subtype) for f in pool).items())}
        chosen: list[tuple[Fact, dict]] = []
        if split == "test":
            for qt in ("structure_only", "text_visible", "control"):
                chosen += pick([f for f in pool if f.qtype == qt], docs, PER_TYPE, rng)
        else:
            so = pick([f for f in pool if f.qtype == "structure_only"], docs, DEV_N // 3, rng)
            tv = pick([f for f in pool if f.qtype == "text_visible"], docs, DEV_N // 3, rng)
            chosen = so + tv + pick([f for f in pool if f.qtype == "control"], docs, DEV_N - len(so) - len(tv), rng)
        qs, natural = [], []
        for i, (f, c) in enumerate(chosen, 1):
            nat = rng.random() < NATURAL_SHARE
            q = to_question(f, c, split, i, nat)
            qs.append(q)
            if nat:
                natural.append(q.qid)
        out[split] = qs
        summary["questions"][split] = {
            "total": len(qs),
            "by_qtype": dict(sorted(Counter(q.qtype for q in qs).items())),
            "by_template": dict(sorted(Counter(q.template for q in qs).items())),
            "by_qtype_template": {f"{a}/{b}": n for (a, b), n in sorted(Counter((q.qtype, q.template) for q in qs).items())},
            "by_pair": dict(sorted(Counter(q.qid.split(":")[1] for q in qs).items())),
            "by_subtype": dict(sorted(Counter(f"{f.qtype}/{f.subtype}" for f, _ in chosen).items())),
            "distinct_cells_changed": len({f.new.id for f, _ in chosen if f.changed}),
            "natural_phrasing": natural,
        }
    for split, name in (("test", "qa_test.json"), ("dev", "qa_dev.json")):
        (HERE / name).write_text(json.dumps([q.model_dump(mode="json") for q in out[split]], indent=1,
                                            ensure_ascii=False) + "\n", encoding="utf-8")
    (HERE / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


if __name__ == "__main__":
    s = build()
    for split, q in s["questions"].items():
        print(split, q["total"], q["by_qtype"], q["by_template"])
