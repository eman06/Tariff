"""Watch-list alerts (F6): when Flow B finds a V/C/A/S change in a watched service, email the watcher.

Watches live in the API database (api/flow_c.py, table `watch`); this module only matches and sends.
Mail goes through the Resend REST API with RESEND_API_KEY (environment or .env). Without a key it runs
in dry-run mode and appends each message to data/flow_c/outbox.jsonl instead of sending it.
"""
from __future__ import annotations

import html
import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional, Protocol

from flow_c.contracts import ChangeRecord
from flow_c.llm import _load_env   # noqa: F401  (imported for its side effect: .env is loaded once)

try:
    from rapidfuzz import fuzz
except ImportError:   # CI installs only the core deps; fall back to substring matching
    fuzz = None

ROOT = Path(__file__).resolve().parents[1]
OUTBOX = ROOT / "data" / "flow_c" / "outbox.jsonl"
RESEND_URL = "https://api.resend.com/emails"
ALERT_IMPACTS = {"V", "C", "A", "S"}
FUZZY_MIN = 85
IMPACT_NAMES = {"V": "amount changed", "C": "condition changed", "A": "applicability changed", "S": "scope or basis changed"}


class WatchLike(Protocol):
    email: str
    service: str
    family: Optional[str]


def service_matches(watched: str, service: str) -> bool:
    w, s = " ".join(watched.casefold().split()), " ".join(service.casefold().split())
    if not w:
        return False
    if fuzz is not None:
        return fuzz.token_set_ratio(w, s) >= FUZZY_MIN
    return w in s


def confidence(c: ChangeRecord) -> Optional[float]:
    """Alignment score of a matched pair of rows. Added/removed rows have no pair (their align_score is the best
    rejected match), so they get None and are not filtered by the threshold."""
    if c.align_score is None or c.operation.endswith(("_add", "_remove")):
        return None
    return c.align_score


def match(changes: list[ChangeRecord], watches: list[WatchLike], min_confidence: float,
          family: Optional[str] = None) -> list[tuple[WatchLike, list[ChangeRecord]]]:
    """Watches with the structural V/C/A/S changes that concern them. `family` is the family of the version pair;
    a watch restricted to a family only matches when the pair's family is known and equal."""
    keep = [c for c in changes if c.source == "structural" and c.impact in ALERT_IMPACTS
            and (confidence(c) is None or confidence(c) >= min_confidence)]
    out = []
    for w in watches:
        if w.family and w.family != family:
            continue
        hits = [c for c in keep if service_matches(w.service, c.service)]
        if hits:
            out.append((w, hits))
    return out


def render(watch: WatchLike, changes: list[ChangeRecord], pair: str) -> tuple[str, str]:
    subject = f"Tariff: {len(changes)} change{'s' if len(changes) != 1 else ''} to '{watch.service}' ({pair})"
    items = []
    for c in changes:
        delta = f" ({c.delta_pct:+g}%)" if c.delta_pct is not None else ""
        old_new = (f"<br><s>{html.escape(c.old_text)}</s> &rarr; {html.escape(c.new_text)}"
                   if c.old_text and c.new_text else "")
        items.append(f"<li><b>{html.escape(c.service)}</b>: {IMPACT_NAMES.get(c.impact or '', c.impact)}{delta}"
                     f"{old_new}{'<br>' + html.escape(c.note) if c.note else ''}</li>")
    body = (f"<p>A new version changes a service you watch (<i>{html.escape(watch.service)}</i>), "
            f"version pair <code>{html.escape(pair)}</code>:</p><ul>{''.join(items)}</ul>"
            f"<p style='color:#666;font-size:12px'>Changes found automatically by Tariff; check the cited documents before acting.</p>")
    return subject, body


def send(email: str, subject: str, body_html: str) -> dict:
    """Send through Resend, or write to the outbox when RESEND_API_KEY is not set."""
    key = os.environ.get("RESEND_API_KEY")
    if not key:
        OUTBOX.parent.mkdir(parents=True, exist_ok=True)
        with OUTBOX.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"at": datetime.now(timezone.utc).isoformat(), "to": email, "subject": subject,
                                "html": body_html}, ensure_ascii=False) + "\n")
        return {"status": "dry_run", "outbox": OUTBOX.name}
    sender = os.environ.get("RESEND_FROM", "Tariff <onboarding@resend.dev>")
    req = urllib.request.Request(RESEND_URL, data=json.dumps({"from": sender, "to": [email], "subject": subject,
                                                              "html": body_html}).encode(),
                                 headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                                          "User-Agent": "tariff-alerts/0.1"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return {"status": "sent", "id": json.loads(r.read()).get("id")}
    except urllib.error.HTTPError as e:
        return {"status": "error", "error": f"{e.code} {e.read().decode(errors='replace')[:200]}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"status": "error", "error": repr(e)[:200]}


def run(pair: str, watches: list[WatchLike], min_confidence: float, family: Optional[str] = None) -> dict:
    """Match the pair's structural change records against the watches and email every matched watcher."""
    from flow_c.pipeline import load_changes

    new_doc = pair.split("__", 1)[-1]
    changes, files = load_changes({new_doc}, "structural")
    changes = [c for c in changes or [] if c.pair == pair]
    sent = []
    for w, cs in match(changes, watches, min_confidence, family):
        subject, body = render(w, cs, pair)
        sent.append({"email": w.email, "service": w.service, "changes": [c.change_id for c in cs], **send(w.email, subject, body)})
    return {"pair": pair, "family": family, "change_files": [f for f in files if f.startswith(pair + ".")], "n_changes": len(changes), "alerts": sent}
