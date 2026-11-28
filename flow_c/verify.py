"""Citation check, in code: an answer stands only if every cited cell exists, comes from a valid version, and
the quoted value is the cited cell's value. Anything else becomes an abstention with the reason in verify_note.

    1. at least one cell is cited, and every cited id exists in the index
    2. every cited cell's document (the prefix of its id) is one of the valid slice documents
    3. version_used is a valid slice document and at least one cited cell comes from it
    4. value_text parses (flow_a.value_parser) to the same kind/amount/rate/min/max/currency as a cited cell of
       version_used; free-text values must also match after whitespace and case folding
"""
from __future__ import annotations

from typing import Iterable, Optional

from flow_a.value_parser import parse_value
from flow_c.contracts import Answer, CellDoc

_FIELDS = ("kind", "amount", "rate_pct", "minimum", "maximum", "currency")


def doc_of(cell_id: str) -> str:
    """"<doc_id>:p<page>:t<k>:r<row>:c<col>" -> "<doc_id>"."""
    return cell_id.split(":", 1)[0]


def same_value(a: str, b: str) -> bool:
    pa, pb = parse_value(a), parse_value(b)
    if any(getattr(pa, f) != getattr(pb, f) for f in _FIELDS):
        return False
    if pa.kind == "text":
        return " ".join(a.split()).casefold() == " ".join(b.split()).casefold()
    return True


def _fail(a: Answer, note: str) -> Answer:
    return a.model_copy(update={"abstained": True, "verified": False, "verify_note": note,
                                "abstain_reason": a.abstain_reason or f"answer failed the citation check: {note}"})


def verify(answer: Answer, cells_by_id: dict[str, CellDoc], slice_docs: Optional[Iterable[str]] = None) -> Answer:
    """`slice_docs`: the documents of the valid slices (the pipeline always passes them; None skips check 2)."""
    if answer.abstained:
        return answer.model_copy(update={"verified": False, "verify_note": "nothing to check: the model abstained"})
    if not answer.cited_cells:
        return _fail(answer, "no cell cited")
    missing = [c for c in answer.cited_cells if c not in cells_by_id]
    if missing:
        return _fail(answer, f"cited cell(s) not in the index: {', '.join(missing)}")
    allowed = set(slice_docs) if slice_docs is not None else None
    if allowed is not None:
        outside = [c for c in answer.cited_cells if doc_of(c) not in allowed]
        if outside:
            return _fail(answer, f"cited cell(s) from a version not valid for the period: {', '.join(outside)}")
    v = answer.version_used
    if not v or (allowed is not None and v not in allowed):
        return _fail(answer, f"version_used {v!r} is not a valid version for the period")
    own = [c for c in answer.cited_cells if doc_of(c) == v]
    if not own:
        return _fail(answer, f"no cited cell belongs to version_used {v}")
    if not answer.value_text:
        return _fail(answer, "no value given")
    for c in own:
        if same_value(answer.value_text, cells_by_id[c].value_text):
            return answer.model_copy(update={"verified": True, "verify_note": f"value matches cell {c}"})
    shown = "; ".join(f"{c} = {cells_by_id[c].value_text!r}" for c in own)
    return _fail(answer, f"value {answer.value_text!r} does not match the cited cell ({shown})")
