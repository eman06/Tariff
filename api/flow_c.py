"""Flow C endpoints (Umaima): /ask (F5) and the watch-list (F6). Included by api.main.

The ask pipeline runs on the corpus documents (corpus/manifest.json, data/canonical/) and Flow B's change
records (data/flow_b/changes/); watches are stored per organisation in the `watch` table.
"""
from __future__ import annotations

import json
import re
from datetime import date, datetime
from pathlib import Path
from typing import Literal, Optional

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlmodel import Field, SQLModel, select

from api.auth import User, current_user
from api.db import _now, session

ROOT = Path(__file__).resolve().parents[1]
router = APIRouter()


class Watch(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    org_id: str = Field(index=True)
    email: str
    service: str                                     # free text, matched against the change's row label path
    family: Optional[str] = None                     # corpus family, e.g. "meezan_soc"; None = any bank
    created_at: datetime = Field(default_factory=_now)


class AskIn(BaseModel):
    question: str
    condition: Literal["B1", "B2", "P"] = "P"
    today: Optional[date] = None
    family: Optional[str] = None


class WatchIn(BaseModel):
    email: str
    service: str
    family: Optional[str] = None


class RunIn(BaseModel):
    pair: str                                        # "<old doc>__<new doc>", as in flow_b/pairs.json
    min_confidence: float = 0.7                      # alignment score threshold (not yet tuned on the dev pair)


# ------------------------------------------------------------------ ask (F5)
@router.post("/ask")
def ask(body: AskIn, user: User = Depends(current_user)) -> dict:
    from flow_c import pipeline
    if not body.question.strip():
        raise HTTPException(422, "empty question")
    trace: dict = {}
    try:
        a = pipeline.ask(body.question, condition=body.condition, today=body.today, family=body.family, trace=trace)
    except (ImportError, FileNotFoundError) as e:
        raise HTTPException(503, f"question answering is not set up on this server: {e}") from e
    return {**a.model_dump(mode="json"), "trace": trace}


@router.get("/ask/families")
def ask_families(user: User = Depends(current_user)) -> list[dict]:
    try:
        from flow_c.validity import load_versions
        versions = load_versions()
    except (ImportError, FileNotFoundError):
        return []
    fams: dict[str, dict] = {}
    for v in versions:
        f = fams.setdefault(v.family, {"family": v.family, "bank": v.bank, "versions": 0})
        f["versions"] += 1
    return sorted(fams.values(), key=lambda f: f["family"])


# ------------------------------------------------------------------ watch-list (F6)
@router.get("/watch")
def list_watches(user: User = Depends(current_user)) -> list[Watch]:
    with session() as s:
        return list(s.exec(select(Watch).where(Watch.org_id == user.org_id).order_by(Watch.id)).all())


@router.post("/watch", status_code=201)
def add_watch(body: WatchIn, user: User = Depends(current_user)) -> Watch:
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", body.email.strip()):
        raise HTTPException(422, "not an email address")
    if not body.service.strip():
        raise HTTPException(422, "name the service to watch")
    with session() as s:
        w = Watch(org_id=user.org_id, email=body.email.strip(), service=body.service.strip(), family=body.family or None)
        s.add(w)
        s.commit()
        s.refresh(w)
        return w


@router.delete("/watch/{wid}")
def delete_watch(wid: int, user: User = Depends(current_user)) -> dict:
    with session() as s:
        w = s.get(Watch, wid)
        if not w or w.org_id != user.org_id:
            raise HTTPException(404, "watch not found")
        s.delete(w)
        s.commit()
    return {"deleted": wid}


@router.get("/watch/pairs")
def change_pairs(user: User = Depends(current_user)) -> list[str]:
    """Version pairs that have Flow B structural change records."""
    from flow_c.pipeline import CHANGES_DIR
    return sorted({f.name.split(".", 1)[0] for f in CHANGES_DIR.glob("*.structural*.json")}) if CHANGES_DIR.exists() else []


def _pair_family(pair: str) -> Optional[str]:
    pairs = ROOT / "flow_b" / "pairs.json"
    if pairs.exists():
        for p in json.loads(pairs.read_text(encoding="utf-8"))["pairs"]:
            if p["id"] == pair:
                return p["family"]
    try:
        from flow_c.validity import load_versions
        new = pair.split("__", 1)[-1]
        return next((v.family for v in load_versions() if v.doc_id == new), None)
    except (ImportError, FileNotFoundError):
        return None


@router.post("/watch/run")
def run_watches(body: RunIn, user: User = Depends(current_user)) -> dict:
    from flow_c.alerts import run
    with session() as s:
        watches = list(s.exec(select(Watch).where(Watch.org_id == user.org_id)).all())
    return run(body.pair, watches, body.min_confidence, _pair_family(body.pair))
