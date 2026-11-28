"""API flow on a generated PDF: family → upload → ingest (sync, PyMuPDF) → tables → page image."""
import importlib

import pymupdf
import pytest
from fastapi.testclient import TestClient


def _pdf() -> bytes:
    d = pymupdf.open()
    p = d.new_page()
    rows = [("Service", "Charge"), ("Cheque book", "Rs. 500/-"), ("Pay order", "Rs. 300/-")]
    y = 100
    for a, b in rows:
        p.insert_text((72, y + 14), a)
        p.insert_text((300, y + 14), b)
        p.draw_line((60, y), (450, y))
        y += 24
    p.draw_line((60, y), (450, y))
    for x in (60, 290, 450):
        p.draw_line((x, 100), (x, y))
    return d.tobytes()


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_URL", f"sqlite:///{(tmp_path / 'db.sqlite').as_posix()}")
    monkeypatch.setenv("STORAGE_DIR", str(tmp_path / "store"))
    monkeypatch.setenv("INGEST_SYNC", "1")
    monkeypatch.setenv("INGEST_PARSER", "pymupdf")
    monkeypatch.delenv("SUPABASE_JWT_SECRET", raising=False)
    monkeypatch.delenv("CELERY_BROKER_URL", raising=False)
    import api.db, api.storage, api.main
    api.db.reset_engine()
    importlib.reload(api.storage)
    importlib.reload(api.main)
    return TestClient(api.main.app)


def test_upload_ingest_and_view(client):
    fam = client.post("/families", json={"bank": "Test Bank", "name": "Test SOC"}).json()
    r = client.post(f"/families/{fam['id']}/versions",
                    files={"file": ("soc.pdf", _pdf(), "application/pdf")},
                    data={"period_label": "Jan–Jun 2026", "effective_from": "2026-01-01"})
    assert r.status_code == 202, r.text
    vid, jid = r.json()["version_id"], r.json()["job_id"]
    assert client.get(f"/jobs/{jid}").json()["state"] == "done"
    v = client.get(f"/versions/{vid}").json()
    assert v["version"]["n_pages"] == 1 and v["pages"][0]["text_layer"] == "ok"
    tables = client.get(f"/versions/{vid}/tables").json()["tables"]
    assert tables and any(r["key"] == "cheque book" for t in tables for r in t["rows"])
    img = client.get(f"/versions/{vid}/pages/1.png")
    assert img.status_code == 200 and img.content[:4] == b"\x89PNG"


def test_rejects_non_pdf_and_duplicates(client):
    fam = client.post("/families", json={"bank": "B", "name": "N"}).json()
    assert client.post(f"/families/{fam['id']}/versions", files={"file": ("x.pdf", b"hello", "application/pdf")}).status_code == 415
    pdf = _pdf()
    assert client.post(f"/families/{fam['id']}/versions", files={"file": ("a.pdf", pdf, "application/pdf")}).status_code == 202
    assert client.post(f"/families/{fam['id']}/versions", files={"file": ("a.pdf", pdf, "application/pdf")}).status_code == 409


def test_other_org_cannot_see_family(client, monkeypatch):
    import jwt
    fam = client.post("/families", json={"bank": "B", "name": "N"}).json()
    monkeypatch.setenv("SUPABASE_JWT_SECRET", "s3cret")
    tok = jwt.encode({"sub": "u2", "aud": "authenticated", "app_metadata": {"org_id": "other"}}, "s3cret", algorithm="HS256")
    assert client.get(f"/families/{fam['id']}/versions", headers={"Authorization": f"Bearer {tok}"}).status_code == 404
    assert client.get("/families").status_code == 401
