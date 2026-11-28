"""Ingestion job for one uploaded version (feature F1 → F2).

    page quality → table extraction (Docling, PyMuPDF if Docling is unavailable) → canonical
    tables → vision fallback on flagged pages (only if GEMINI_API_KEY is set)

Runs as a Celery task when CELERY_BROKER_URL is set (docker compose), otherwise in a
background thread so the API also works on a laptop without Redis.
"""
from __future__ import annotations

import json
import os
import threading
import time
import traceback
from datetime import datetime, timezone

from api.db import Job, Version, session
from api.storage import storage


def _update(job_id: int, **kw) -> None:
    with session() as s:
        job = s.get(Job, job_id)
        for k, v in kw.items():
            setattr(job, k, v)
        job.updated_at = datetime.now(timezone.utc)
        s.add(job)
        s.commit()


def _parser():
    want = os.environ.get("INGEST_PARSER", "docling")
    if want == "docling":
        try:
            import docling  # noqa: F401
            from flow_a.extractors import extract_docling
            return "docling", extract_docling
        except ImportError:
            pass
    from flow_a.extractors import extract_pymupdf
    return "pymupdf", extract_pymupdf


def ingest(job_id: int) -> None:
    from flow_a.canonical import canonicalise
    from flow_a.extractors import page_infos

    t0 = time.perf_counter()
    st = storage()
    with session() as s:
        job = s.get(Job, job_id)
        v = s.get(Version, job.version_id)
        vid, pdf_key = v.id, v.pdf_key
    try:
        _update(job_id, state="running", step="checking text layer")
        pdf = st.path(pdf_key)
        infos, n_pages = page_infos(pdf)
        pages_key = f"versions/{vid}/pages.json"
        st.put(pages_key, json.dumps([i.model_dump() for i in infos]).encode())

        name, extract = _parser()
        _update(job_id, step=f"extracting tables ({name})")
        doc = canonicalise(extract(pdf, f"v{vid}"), pdf)

        flagged = [i.page for i in infos if i.needs_vlm]
        key = os.environ.get("GEMINI_API_KEY")
        if flagged and key and name == "docling":
            from flow_a.vlm import apply_fallback
            _update(job_id, step=f"vision fallback on {len(flagged)} pages")
            log = st.path(f"versions/{vid}/vlm_calls.jsonl")
            log.parent.mkdir(parents=True, exist_ok=True)
            doc = apply_fallback(doc, pdf, flagged, key, log)

        canon_key = f"versions/{vid}/canonical.json"
        st.put(canon_key, doc.model_dump_json().encode())
        with session() as s:
            v = s.get(Version, vid)
            v.n_pages, v.parser, v.canonical_key, v.pages_key = n_pages, doc.parser, canon_key, pages_key
            s.add(v)
            s.commit()
        _update(job_id, state="done", step=None, seconds=round(time.perf_counter() - t0, 2))
    except Exception as e:  # the job record is the error report shown in the UI
        _update(job_id, state="failed", error=f"{e!r}\n{traceback.format_exc(limit=3)}"[:2000],
                seconds=round(time.perf_counter() - t0, 2))


def enqueue(job_id: int) -> None:
    if os.environ.get("CELERY_BROKER_URL"):
        from api.worker import ingest_task
        ingest_task.delay(job_id)
    elif os.environ.get("INGEST_SYNC") == "1":       # tests
        ingest(job_id)
    else:
        threading.Thread(target=ingest, args=(job_id,), daemon=True).start()
