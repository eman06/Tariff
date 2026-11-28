"""Data shapes shared by the Flow C modules (validity, dates, query, index/retrieve, answer/verify,
questions, experiment). Pipeline data from other flows still comes from common/schema.py.

Module interfaces (each module owns its file; these signatures are the agreement between them):

    validity.load_versions(manifest=None) -> list[VersionInfo]
    validity.valid_slices(versions, family, interval) -> list[ValidSlice]
    dates.resolve(expression, today) -> Interval
    query.parse_llm(question, today, backend="api") -> tuple[ParsedQuery | None, CallLog]
    query.parse_regex(question, today) -> ParsedQuery
    index.build_cells(source="gold" | "canonical", parser="pymupdf") -> list[CellDoc]
    retrieve.Retriever(cells).search(text, k=5, allowed_docs=None, mode="hybrid") -> list[Hit]
    answer.answer(question, query, interval, slices, hits, changes, condition, seed) -> Answer
    verify.verify(answer, cells_by_id) -> Answer

Ids. A cell id is "<table_id>:r<row>:c<col>" and a table id is "<doc_id>:p<page>:t<k>" (schema.Table),
so the doc id of any cited cell can be read from the id itself. Flow B row ids are "<table_id>:r<row>".
"""
from __future__ import annotations

from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel, Field

from common.schema import ParsedValue

Condition = Literal["B1", "B2", "P"]
QType = Literal["structure_only", "text_visible", "control"]
Impact = Literal["N", "V", "C", "A", "S"]


class VersionInfo(BaseModel):
    """One document of a family, from corpus/manifest.json (or the API's Version table)."""
    doc_id: str
    family: str
    bank: str
    kind: Literal["base", "addendum", "changes_list"]
    status: Literal["in_force", "superseded", "upcoming", "withdrawn"]
    effective_from: date
    effective_to: Optional[date] = None        # None: open-ended until the next version
    date_source: Literal["stated", "inferred"] = "stated"
    base_doc_id: Optional[str] = None          # addenda: the base version they patch


class Interval(BaseModel):
    """A closed date interval [start, end] resolved by code from a time expression."""
    start: date
    end: date
    expression: Optional[str] = None           # the raw expression the LLM / regex extracted
    assumed_today: bool = False                # True when the question had no date
    note: str = ""                             # assumption shown to the user


class ValidSlice(BaseModel):
    """Which documents govern a family for part of an interval, in precedence order."""
    start: date
    end: date
    doc_ids: list[str]                         # latest patch first, base last
    upcoming: list[str] = Field(default_factory=list)   # published but not yet in force on `end`
    conflict: list[str] = Field(default_factory=list)   # documents claiming the same dates without a patch relation
    date_source: Literal["stated", "inferred"] = "stated"


class ParsedQuery(BaseModel):
    service: str
    customer_type: Optional[str] = None
    account_type: Optional[str] = None
    time_expression: Optional[str] = None      # raw text, e.g. "last half-year"; never a resolved date
    family: Optional[str] = None               # e.g. "meezan_soc" when the bank is named


class CellDoc(BaseModel):
    """One retrievable unit: a value cell with its row label path and column header."""
    cell_id: str
    doc_id: str
    family: str
    page: int
    table_id: str
    row_path: list[str]
    column: str
    value_text: str
    value: Optional[ParsedValue] = None

    def text(self) -> str:
        return f"{' › '.join(self.row_path)} | {self.column} | {self.value_text}"


class Hit(BaseModel):
    cell: CellDoc
    score: float
    rank: int


class ChangeRecord(BaseModel):
    """Mirror of flow_b.changes.ChangeRecord (Ali). Same shape for P (structural) and B2 (text_diff)."""
    change_id: str
    pair: str
    source: Literal["structural", "text_diff"]
    operation: str
    impact: Optional[Impact] = None
    secondary: list[Impact] = Field(default_factory=list)
    impact_by: Optional[str] = None
    old_rid: Optional[str] = None
    new_rid: Optional[str] = None
    service: str = ""
    column: Optional[str] = None
    old_text: Optional[str] = None
    new_text: Optional[str] = None
    old_value: Optional[ParsedValue] = None
    new_value: Optional[ParsedValue] = None
    delta_pct: Optional[float] = None
    align_score: Optional[float] = None
    align_method: Optional[str] = None
    note: str = ""


class Answer(BaseModel):
    question: str
    condition: Condition
    value_text: Optional[str] = None
    version_used: Optional[str] = None         # doc id
    effective_date: Optional[date] = None
    cited_cells: list[str] = Field(default_factory=list)
    what_changed: str = ""
    claims_change: bool = False                # the answer says the fee changed (RQ3 false-change rate)
    abstained: bool = False
    abstain_reason: Optional[str] = None
    text: str = ""                             # the sentence shown to the user
    verified: bool = False                     # set by verify.verify
    verify_note: str = ""
    model: Optional[str] = None
    seed: Optional[int] = None
    latency_s: Optional[float] = None
    cost_usd: Optional[float] = None


class QAQuestion(BaseModel):
    """One labelled question (flow_c/questions/*.json). Drafts stay `draft: true` until a member checks them."""
    qid: str
    split: Literal["dev", "test"]
    qtype: QType
    template: str                              # fee_on_date | fee_no_date | what_changed | went_up | condition_applies
    question: str
    family: str
    today: date                                # the "today" the question is asked on (undated questions)
    gold_interval: Interval
    gold_value_text: Optional[str] = None
    gold_version: Optional[str] = None         # doc id
    gold_cells: list[str] = Field(default_factory=list)
    gold_changed: Optional[bool] = None        # did the fee change in the interval / between the versions
    rewritten_by_hand: bool = False
    draft: bool = True
    annotator: str = ""
