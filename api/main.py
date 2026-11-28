"""Tariff API (Flow A endpoints: families, upload, ingestion status, viewer data).

    uvicorn api.main:app --reload --port 8000
Flow B adds /compare, Flow C adds /ask and /watch in their own routers.
"""
from __future__ import annotations

import hashlib
import json
import os
from datetime import date
from typing import Optional

import pymupdf
from fastapi import Depends, FastAPI, File, Form, HTTPException, Response, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlmodel import select

from api.auth import User, current_user
from api.db import Family, Job, Version, session
from api.flow_c import router as flow_c_router
from api.jobs import enqueue
from api.storage import storage

app = FastAPI(title="Tariff API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=os.environ.get("CORS_ORIGINS", "http://localhost:3000").split(","),
                   allow_methods=["*"], allow_headers=["*"])
app.include_router(flow_c_router)
MAX_UPLOAD = 40 * 1024 * 1024


class FamilyIn(BaseModel):
    bank: str
    name: str
    doc_type: str = "schedule_of_charges"


@app.get("/health")
def health() -> dict:
    return {"ok": True}


# ------------------------------------------------------------------ families
@app.get("/families")
def list_families(user: User = Depends(current_user)) -> list[dict]:
    with session() as s:
        fams = s.exec(select(Family).where(Family.org_id == user.org_id).order_by(Family.bank)).all()
        out = []
        for f in fams:
            n = len(s.exec(select(Version.id).where(Version.family_id == f.id)).all())
            out.append({**f.model_dump(), "versions": n})
        return out


@app.post("/families", status_code=201)
def create_family(body: FamilyIn, user: User = Depends(current_user)) -> Family:
    with session() as s:
        f = Family(org_id=user.org_id, **body.model_dump())
        s.add(f)
        s.commit()
        s.refresh(f)
        return f


def _family(s, fid: int, user: User) -> Family:
    f = s.get(Family, fid)
    if not f or f.org_id != user.org_id:
        raise HTTPException(404, "family not found")
    return f


def _version(s, vid: int, user: User) -> Version:
    v = s.get(Version, vid)
    if not v or v.org_id != user.org_id:
        raise HTTPException(404, "version not found")
    return v


# ------------------------------------------------------------------ versions (F1)
@app.get("/families/{fid}/versions")
def list_versions(fid: int, user: User = Depends(current_user)) -> dict:
    with session() as s:
        f = _family(s, fid, user)
        vs = s.exec(select(Version).where(Version.family_id == fid)
                    .order_by(Version.effective_from.is_(None), Version.effective_from, Version.id)).all()
        jobs = {j.version_id: j for j in s.exec(select(Job).where(Job.version_id.in_([v.id for v in vs]))).all()} if vs else {}
        return {"family": f, "versions": [{**v.model_dump(), "job": jobs.get(v.id)} for v in vs]}


@app.post("/families/{fid}/versions", status_code=202)
async def upload_version(
    fid: int,
    file: UploadFile = File(...),
    period_label: Optional[str] = Form(None),
    effective_from: Optional[date] = Form(None),
    effective_to: Optional[date] = Form(None),
    kind: str = Form("base"),
    status: str = Form("in_force"),
    base_version_id: Optional[int] = Form(None),
    user: User = Depends(current_user),
) -> dict:
    if kind not in ("base", "addendum", "changes_list"):
        raise HTTPException(422, "kind must be base, addendum or changes_list")
    if status not in ("in_force", "superseded", "upcoming", "withdrawn"):
        raise HTTPException(422, "status must be in_force, superseded, upcoming or withdrawn")
    data = await file.read()
    if len(data) > MAX_UPLOAD:
        raise HTTPException(413, "file larger than 40 MB")
    if data[:4] != b"%PDF":
        raise HTTPException(415, "only PDF files are accepted")
    try:
        with pymupdf.open(stream=data, filetype="pdf") as d:
            n_pages = len(d)
    except Exception as e:
        raise HTTPException(415, f"unreadable PDF: {e}") from e
    sha = hashlib.sha256(data).hexdigest()
    with session() as s:
        _family(s, fid, user)
        dup = s.exec(select(Version).where(Version.family_id == fid, Version.sha256 == sha)).first()
        if dup:
            raise HTTPException(409, f"this file is already version {dup.id} of the family")
        v = Version(family_id=fid, org_id=user.org_id, filename=file.filename or "upload.pdf", sha256=sha,
                    period_label=period_label, effective_from=effective_from, effective_to=effective_to,
                    date_source="stated" if effective_from else "inferred", kind=kind, status=status,
                    base_version_id=base_version_id, n_pages=n_pages)
        s.add(v)
        s.commit()
        s.refresh(v)
        v.pdf_key = f"versions/{v.id}/source.pdf"
        storage().put(v.pdf_key, data)
        job = Job(version_id=v.id)
        s.add(v)
        s.add(job)
        s.commit()
        s.refresh(job)
        vid, jid = v.id, job.id
    enqueue(jid)
    return {"version_id": vid, "job_id": jid}


@app.get("/jobs/{jid}")
def get_job(jid: int, user: User = Depends(current_user)) -> Job:
    with session() as s:
        j = s.get(Job, jid)
        if not j:
            raise HTTPException(404, "job not found")
        _version(s, j.version_id, user)
        return j


# ------------------------------------------------------------------ viewer (F2)
@app.get("/versions/{vid}")
def get_version(vid: int, user: User = Depends(current_user)) -> dict:
    with session() as s:
        v = _version(s, vid, user)
        job = s.exec(select(Job).where(Job.version_id == vid).order_by(Job.id.desc())).first()
        pages = json.loads(storage().get(v.pages_key)) if v.pages_key else []
        return {"version": v, "family": s.get(Family, v.family_id), "job": job, "pages": pages}


@app.get("/versions/{vid}/tables")
def get_tables(vid: int, page: Optional[int] = None, user: User = Depends(current_user)) -> dict:
    with session() as s:
        v = _version(s, vid, user)
        if not v.canonical_key:
            raise HTTPException(409, "version is still being processed")
        doc = json.loads(storage().get(v.canonical_key))
    tables = [t for t in doc["tables"] if page is None or t["page"] == page]
    return {"parser": doc["parser"], "parser_version": doc["parser_version"], "n_pages": doc["n_pages"], "tables": tables}


@app.get("/versions/{vid}/pages/{n}.png")
def page_image(vid: int, n: int, dpi: int = 110, user: User = Depends(current_user)) -> Response:
    dpi = max(50, min(dpi, 200))
    st = storage()
    with session() as s:
        v = _version(s, vid, user)
    key = f"versions/{vid}/img/p{n:03d}_{dpi}.png"
    if not st.exists(key):
        with pymupdf.open(st.path(v.pdf_key)) as d:
            if not 1 <= n <= len(d):
                raise HTTPException(404, "page out of range")
            st.put(key, d[n - 1].get_pixmap(dpi=dpi).tobytes("png"))
    return Response(st.get(key), media_type="image/png", headers={"Cache-Control": "private, max-age=86400"})


@app.get("/versions/{vid}/pages/{n}/size")
def page_size(vid: int, n: int, user: User = Depends(current_user)) -> dict:
    """Page size in PDF points, so the viewer can draw table boxes on the page image."""
    with session() as s:
        v = _version(s, vid, user)
    with pymupdf.open(storage().path(v.pdf_key)) as d:
        if not 1 <= n <= len(d):
            raise HTTPException(404, "page out of range")
        r = d[n - 1].rect
        return {"width": r.width, "height": r.height}
