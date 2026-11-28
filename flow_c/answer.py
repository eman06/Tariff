"""Answer generation (one prompt template for B1, B2 and P; only the change information differs).

    B1  retrieved cells only
    B2  + Flow B text-diff notes (source="text_diff") on the retrieved rows
    P   + Flow B structural change records (source="structural") with impact V/C/A/S on the retrieved rows

The model writes the answer as JSON. It never does dates or arithmetic: the effective date is set here from
the version metadata, and any percentage it may quote is ChangeRecord.delta_pct, computed by Flow B's code.
Document text reaches the model only inside JSON-encoded data blocks (prompt-injection guard).
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path
from string import Template
from typing import Optional

from pydantic import BaseModel, Field

from flow_c.contracts import Answer, ChangeRecord, Condition, Hit, Interval, ParsedQuery, ValidSlice, VersionInfo
from flow_c.llm import DEFAULT_BACKEND

PROMPT = Path(__file__).with_name("prompts") / "answer_v1.txt"
SYSTEM, USER = PROMPT.read_text(encoding="utf-8").split("---USER---\n")
TEMPERATURE = 0.2
P_IMPACTS = {"V", "C", "A", "S"}


class AnswerOut(BaseModel):
    value_text: Optional[str] = None
    version_used: Optional[str] = None
    effective_date: Optional[str] = None
    cited_cells: list[str] = Field(default_factory=list)
    what_changed: str = ""
    claims_change: bool = False
    abstain: bool = False
    abstain_reason: Optional[str] = None
    text: str = ""


def row_id(cell_id: str) -> str:
    """"<table_id>:r<row>:c<col>" -> "<table_id>:r<row>" (the Flow B row id)."""
    return cell_id.rsplit(":c", 1)[0]


def select_changes(condition: Condition, changes: Optional[list[ChangeRecord]], hits: list[Hit]) -> list[ChangeRecord]:
    """The change records a condition shows for the retrieved rows."""
    if condition == "B1" or not changes:
        return []
    rows = {row_id(h.cell.cell_id) for h in hits}

    def on_rows(c: ChangeRecord) -> bool:
        return any(rid and any(r == rid or r.startswith(rid + ":") for r in rows) for rid in (c.old_rid, c.new_rid))

    if condition == "B2":
        return [c for c in changes if c.source == "text_diff" and on_rows(c)]
    return [c for c in changes if c.source == "structural" and c.impact in P_IMPACTS and on_rows(c)]


def _data(obj) -> str:
    """JSON with '<' escaped, so document text cannot close a data block."""
    return json.dumps(obj, ensure_ascii=False, indent=1, default=str).replace("<", "\\u003c")


def _effective(doc_id: str, slices: list[ValidSlice], versions: dict[str, VersionInfo]) -> tuple[Optional[date], str]:
    if doc_id in versions:
        return versions[doc_id].effective_from, versions[doc_id].date_source
    for s in slices:   # no version metadata: the first day the document governs within the interval
        if doc_id in s.doc_ids:
            return s.start, s.date_source
    return None, "inferred"


def build_prompt(question: str, interval: Interval, slices: list[ValidSlice], hits: list[Hit],
                 changes: Optional[list[ChangeRecord]], condition: Condition,
                 versions: dict[str, VersionInfo]) -> str:
    vers = []
    for s in sorted(slices, key=lambda s: s.start, reverse=True):
        docs = []
        for d in s.doc_ids:
            eff, src = _effective(d, slices, versions)
            docs.append({"doc_id": d, "kind": versions[d].kind if d in versions else None,
                         "effective_from": eff, "date_source": src})
        vers.append({"governs_from": s.start, "governs_to": s.end, "documents_latest_patch_first": docs,
                     "upcoming": [{"doc_id": u, "effective_from": _effective(u, slices, versions)[0]} for u in s.upcoming],
                     "conflict": s.conflict})
    cells = [{"cell_id": h.cell.cell_id, "doc_id": h.cell.doc_id, "page": h.cell.page, "row": h.cell.row_path,
              "column": h.cell.column, "value": h.cell.value_text} for h in hits]
    if condition == "B1":
        chg = "not used"
    elif changes is None:
        chg = "no change records are available for these versions"
    else:
        chg = _data([{"change_id": c.change_id, "pair": c.pair, "operation": c.operation, "impact": c.impact,
                      "service": c.service, "column": c.column, "old": c.old_text, "new": c.new_text,
                      "delta_pct": c.delta_pct, "note": c.note} for c in select_changes(condition, changes, hits)])
    asked = f"{question}\n(asked period: {interval.start} to {interval.end}{'; ' + interval.note if interval.note else ''})"
    return Template(USER).substitute(question=_data(asked), versions=_data(vers), cells=_data(cells), changes=chg)


def answer(question: str, query: ParsedQuery, interval: Interval, slices: list[ValidSlice], hits: list[Hit],
           changes: Optional[list[ChangeRecord]], condition: Condition, seed: Optional[int],
           backend: str = DEFAULT_BACKEND, versions: Optional[list[VersionInfo]] = None) -> Answer:
    """`changes=None` means no change records exist for these versions (said in the answer); `versions` gives
    the effective dates (without it, the first day each document governs inside the interval is used)."""
    base = Answer(question=question, condition=condition, seed=seed)
    if not slices:
        return base.model_copy(update={"abstained": True, "abstain_reason": "no version of this family is in force for the asked period",
                                       "text": f"No version covers {interval.start} to {interval.end}."})
    if not hits:
        return base.model_copy(update={"abstained": True, "abstain_reason": f"no cell for '{query.service}' in the valid versions",
                                       "text": "I could not find this service in the versions in force for that period."})
    from flow_c.llm import ask

    vmap = {v.doc_id: v for v in versions or []}
    out, log = ask(backend, SYSTEM, build_prompt(question, interval, slices, hits, changes, condition, vmap),
                   AnswerOut, task=f"answer_{condition}", temperature=TEMPERATURE, seed=seed)
    meta = {"model": log.model, "latency_s": log.seconds, "cost_usd": log.cost_usd}
    if out is None:
        return base.model_copy(update={**meta, "abstained": True, "abstain_reason": f"generator failed ({log.error})",
                                       "text": "The answer could not be generated."})
    what = out.what_changed
    if condition != "B1" and changes is None and not what:
        what = "No change records are available for this version."
    eff = _effective(out.version_used, slices, vmap)[0] if out.version_used else None
    return base.model_copy(update={
        **meta, "value_text": out.value_text, "version_used": out.version_used, "effective_date": eff,
        "cited_cells": out.cited_cells, "what_changed": what, "claims_change": out.claims_change,
        "abstained": out.abstain, "abstain_reason": out.abstain_reason, "text": out.text})
