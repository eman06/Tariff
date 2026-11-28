"""Relational model (proposal Section 4.2). SQLite locally, Supabase Postgres in production
(set DATABASE_URL=postgresql+psycopg://...). Canonical tables are stored as JSON files via
api.storage and referenced from Version, so the same files feed Flow B and Flow C."""
from __future__ import annotations

import os
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Literal, Optional

from sqlmodel import Field, Session, SQLModel, create_engine

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DB = f"sqlite:///{(ROOT / 'data' / 'app.db').as_posix()}"


def _now() -> datetime:
    return datetime.now(timezone.utc)


class Family(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    org_id: str = Field(index=True)                  # tenant; from the Supabase JWT, "dev" locally
    bank: str
    name: str                                        # "Meezan Bank SOC"
    doc_type: str = "schedule_of_charges"
    created_at: datetime = Field(default_factory=_now)


VersionKind = Literal["base", "addendum", "changes_list"]
VersionStatus = Literal["in_force", "superseded", "upcoming", "withdrawn"]


class Version(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    family_id: int = Field(foreign_key="family.id", index=True)
    org_id: str = Field(index=True)
    filename: str
    sha256: str = Field(index=True)
    period_label: Optional[str] = None               # "Jul–Dec 2025" as printed
    effective_from: Optional[date] = None
    effective_to: Optional[date] = None
    date_source: str = "stated"                      # stated | inferred
    kind: str = "base"                               # VersionKind
    status: str = "in_force"                         # VersionStatus
    base_version_id: Optional[int] = Field(default=None, foreign_key="version.id")
    n_pages: Optional[int] = None
    parser: Optional[str] = None
    pdf_key: str = ""                                # storage key of the PDF
    canonical_key: Optional[str] = None              # storage key of the canonical JSON
    pages_key: Optional[str] = None                  # storage key of the page-quality JSON
    created_at: datetime = Field(default_factory=_now)


class Job(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    version_id: int = Field(foreign_key="version.id", index=True)
    kind: str = "ingest"
    state: str = "queued"                            # queued | running | done | failed
    step: Optional[str] = None
    error: Optional[str] = None
    seconds: Optional[float] = None
    created_at: datetime = Field(default_factory=_now)
    updated_at: datetime = Field(default_factory=_now)


_engine = None


def engine():
    global _engine
    if _engine is None:
        url = os.environ.get("DATABASE_URL", DEFAULT_DB)
        if url.startswith("sqlite"):
            (ROOT / "data").mkdir(exist_ok=True)
        _engine = create_engine(url, connect_args={"check_same_thread": False} if url.startswith("sqlite") else {})
        SQLModel.metadata.create_all(_engine)
    return _engine


def reset_engine() -> None:   # tests
    global _engine
    _engine = None


def session() -> Session:
    return Session(engine())
