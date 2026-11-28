"""Validity model: which document governs a family on each day of an interval.

    versions = load_versions()                       # from corpus/manifest.json
    valid_slices(versions, "alfalah_soc", Interval(start=date(2025, 1, 1), end=date(2025, 6, 30)))

Rules (pure date logic, no language model):
  * A base version is valid from its effective date until its stated end date, or, when no end is
    stated, until the day before the next base version of the family starts (open-ended if none).
  * An addendum is a patch over its base: it is in force from its own effective date until its stated
    end (else its base's end), and never outside its base's validity. On a day D the documents to read
    are the addenda in force on D, latest effective date first, then the base.
  * `withdrawn` documents are never used (Meezan's amendments published 20 Nov 2024 for 21 Dec 2024
    were deleted on 26 Nov 2024).
  * `changes_list` documents are kept as versions but are never answer sources; a document with
    status `upcoming` that is not yet in force on a slice's last day is listed in `upcoming` so the
    answer can say "changes on <date>".
  * Two base documents of one family valid on the same day have no patch relation: both are listed
    in `conflict` and shown to the user.

The interval is split at every date where the set of governing documents changes, so each slice has
one fixed document list.
"""
from __future__ import annotations

import json
from datetime import date, timedelta
from pathlib import Path

from flow_c.contracts import Interval, ValidSlice, VersionInfo

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "corpus" / "manifest.json"
ONE_DAY = timedelta(days=1)


def _period(period: str) -> tuple[date, date | None]:
    start, _, end = period.partition("/")
    return date.fromisoformat(start), date.fromisoformat(end) if end else None


def load_versions(manifest: dict | str | Path | None = None) -> list[VersionInfo]:
    """VersionInfo for every document in the manifest (a parsed dict, a path, or the default file)."""
    if manifest is None or isinstance(manifest, (str, Path)):
        manifest = json.loads(Path(manifest or MANIFEST).read_text(encoding="utf-8"))
    out = []
    for d in manifest["documents"]:
        start, end = _period(d["period"])
        out.append(VersionInfo(doc_id=d["id"], family=d["family"], bank=d["bank"], kind=d["kind"],
                               status=d["status"], effective_from=start, effective_to=end,
                               date_source=d.get("date_source", "stated")))
    bases = [v for v in out if v.kind == "base" and v.status != "withdrawn"]
    for v in out:
        if v.kind == "addendum":
            home = [b for b in bases if b.family == v.family and b.effective_from <= v.effective_from
                    and (b.effective_to is None or v.effective_from <= b.effective_to)]
            if home:
                v.base_doc_id = max(home, key=lambda b: (b.effective_from, b.doc_id)).doc_id
    return out


def _base_ranges(bases: list[VersionInfo]) -> dict[str, tuple[date, date, bool]]:
    """doc_id -> (first day, last day, end inferred from the next base)."""
    out = {}
    for b in bases:
        if b.effective_to is not None:
            out[b.doc_id] = (b.effective_from, b.effective_to, False)
            continue
        later = [x.effective_from for x in bases if x.effective_from > b.effective_from]
        out[b.doc_id] = (b.effective_from, min(later) - ONE_DAY, True) if later else (b.effective_from, date.max, False)
    return out


def _addendum_range(a: VersionInfo, base_ranges: dict[str, tuple[date, date, bool]]) -> tuple[date, date, bool] | None:
    home = base_ranges.get(a.base_doc_id) if a.base_doc_id else None
    start, end, inferred = a.effective_from, a.effective_to, False
    if home is not None:
        start = max(start, home[0])
        if end is None:
            end, inferred = home[1], home[2]
        end = min(end, home[1])
    if end is None:
        end = date.max
    return (start, end, inferred) if start <= end else None


def valid_slices(versions: list[VersionInfo], family: str, interval: Interval) -> list[ValidSlice]:
    """Split [interval.start, interval.end] into slices, each governed by one fixed list of documents."""
    fam = [v for v in versions if v.family == family and v.status != "withdrawn"]
    bases = [v for v in fam if v.kind == "base"]
    base_ranges = _base_ranges(bases)
    ranges: dict[str, tuple[date, date, bool]] = dict(base_ranges)
    for a in (v for v in fam if v.kind == "addendum"):
        r = _addendum_range(a, base_ranges)
        if r is not None:
            ranges[a.doc_id] = r
    by_id = {v.doc_id: v for v in fam}

    cuts = {interval.start}
    for start, end, _ in ranges.values():
        cuts.add(start)
        if end < date.max:
            cuts.add(end + ONE_DAY)
    cuts |= {v.effective_from for v in fam if v.status == "upcoming"}
    cuts = sorted(c for c in cuts if interval.start <= c <= interval.end)

    slices: list[ValidSlice] = []
    for i, start in enumerate(cuts):
        end = cuts[i + 1] - ONE_DAY if i + 1 < len(cuts) else interval.end
        live = [d for d, (s, e, _) in ranges.items() if s <= start <= e]
        live_bases = sorted((d for d in live if by_id[d].kind == "base"),
                            key=lambda d: (by_id[d].effective_from, d), reverse=True)
        patches = sorted((d for d in live if by_id[d].kind == "addendum"),
                         key=lambda d: (by_id[d].effective_from, d), reverse=True)
        doc_ids = patches + live_bases
        upcoming = sorted((v for v in fam if v.status == "upcoming" and v.effective_from > end),
                          key=lambda v: (v.effective_from, v.doc_id))
        inferred = any(ranges[d][2] or by_id[d].date_source == "inferred" for d in doc_ids)
        s = ValidSlice(start=start, end=end, doc_ids=doc_ids, upcoming=[v.doc_id for v in upcoming],
                       conflict=sorted(live_bases) if len(live_bases) > 1 else [],
                       date_source="inferred" if inferred else "stated")
        prev = slices[-1] if slices else None
        if prev is not None and (prev.doc_ids, prev.upcoming, prev.conflict, prev.date_source) == \
                (s.doc_ids, s.upcoming, s.conflict, s.date_source):
            prev.end = s.end
        else:
            slices.append(s)
    return slices
