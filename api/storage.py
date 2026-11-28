"""File storage behind one small interface: local folder by default; Supabase Storage when
SUPABASE_URL and SUPABASE_SERVICE_KEY are set (bucket STORAGE_BUCKET, default "documents")."""
from __future__ import annotations

import os
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCAL = Path(os.environ.get("STORAGE_DIR", ROOT / "data" / "store"))


class LocalStorage:
    def put(self, key: str, data: bytes) -> None:
        p = LOCAL / key
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)

    def get(self, key: str) -> bytes:
        return (LOCAL / key).read_bytes()

    def exists(self, key: str) -> bool:
        return (LOCAL / key).exists()

    def path(self, key: str) -> Path:
        """A local file path for libraries that need one (PyMuPDF, Docling)."""
        return LOCAL / key


class SupabaseStorage(LocalStorage):
    """Writes through to Supabase Storage and keeps a local cache for parsing."""

    def __init__(self, url: str, service_key: str, bucket: str):
        self.base = f"{url.rstrip('/')}/storage/v1/object/{bucket}"
        self.headers = {"Authorization": f"Bearer {service_key}", "apikey": service_key}

    def put(self, key: str, data: bytes) -> None:
        super().put(key, data)
        req = urllib.request.Request(f"{self.base}/{key}", data=data, method="POST",
                                     headers={**self.headers, "x-upsert": "true", "Content-Type": "application/octet-stream"})
        urllib.request.urlopen(req, timeout=120).close()

    def get(self, key: str) -> bytes:
        if super().exists(key):
            return super().get(key)
        req = urllib.request.Request(f"{self.base}/{key}", headers=self.headers)
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        LocalStorage.put(self, key, data)
        return data

    def exists(self, key: str) -> bool:
        if super().exists(key):
            return True
        try:
            self.get(key)
            return True
        except Exception:
            return False

    def path(self, key: str) -> Path:
        self.get(key)
        return super().path(key)


def storage() -> LocalStorage:
    url, key = os.environ.get("SUPABASE_URL"), os.environ.get("SUPABASE_SERVICE_KEY")
    if url and key:
        return SupabaseStorage(url, key, os.environ.get("STORAGE_BUCKET", "documents"))
    return LocalStorage()
