"""Validity model on the real corpus cases (Alfalah addenda, Meezan withdrawn amendments, upcoming changes)."""
from datetime import date

from flow_c.contracts import Interval, VersionInfo
from flow_c.validity import load_versions, valid_slices


def _v(doc_id, kind, start, end=None, status="superseded", family="alfalah_soc", base=None, source="stated"):
    return VersionInfo(doc_id=doc_id, family=family, bank=family, kind=kind, status=status,
                       effective_from=date.fromisoformat(start),
                       effective_to=date.fromisoformat(end) if end else None, date_source=source, base_doc_id=base)


ALFALAH_H1 = [
    _v("alfalah_2025h1", "base", "2025-01-01", "2025-06-30"),
    _v("alfalah_2025h1_add_feb", "addendum", "2025-02-01", "2025-06-30", base="alfalah_2025h1"),
    _v("alfalah_2025h1_add_mar", "addendum", "2025-03-17", "2025-06-30", base="alfalah_2025h1"),
    _v("alfalah_2025h2", "base", "2025-07-01", "2025-12-31"),
]


def _iv(a, b):
    return Interval(start=date.fromisoformat(a), end=date.fromisoformat(b))


def _plain(slices):
    return [(s.start.isoformat(), s.end.isoformat(), s.doc_ids) for s in slices]


def test_alfalah_jan_jun_2025_addenda_patch_the_base():
    got = valid_slices(ALFALAH_H1, "alfalah_soc", _iv("2025-01-01", "2025-06-30"))
    assert _plain(got) == [
        ("2025-01-01", "2025-01-31", ["alfalah_2025h1"]),
        ("2025-02-01", "2025-03-16", ["alfalah_2025h1_add_feb", "alfalah_2025h1"]),
        ("2025-03-17", "2025-06-30", ["alfalah_2025h1_add_mar", "alfalah_2025h1_add_feb", "alfalah_2025h1"]),
    ]
    assert all(not s.conflict and not s.upcoming and s.date_source == "stated" for s in got)


def test_addenda_stop_with_their_base_and_next_base_takes_over():
    got = valid_slices(ALFALAH_H1, "alfalah_soc", _iv("2025-06-15", "2025-07-15"))
    assert _plain(got) == [
        ("2025-06-15", "2025-06-30", ["alfalah_2025h1_add_mar", "alfalah_2025h1_add_feb", "alfalah_2025h1"]),
        ("2025-07-01", "2025-07-15", ["alfalah_2025h2"]),
    ]


def test_single_day_inside_a_slice():
    got = valid_slices(ALFALAH_H1, "alfalah_soc", _iv("2025-03-01", "2025-03-01"))
    assert _plain(got) == [("2025-03-01", "2025-03-01", ["alfalah_2025h1_add_feb", "alfalah_2025h1"])]


def test_open_ended_base_runs_until_the_day_before_the_next_base():
    vs = [_v("a", "base", "2024-01-01"), _v("b", "base", "2024-07-01")]
    got = valid_slices(vs, "alfalah_soc", _iv("2024-06-01", "2024-08-01"))
    assert _plain(got) == [("2024-06-01", "2024-06-30", ["a"]), ("2024-07-01", "2024-08-01", ["b"])]
    assert got[0].date_source == "inferred" and got[1].date_source == "stated"


def test_meezan_withdrawn_amendments_are_never_used():
    # published 20 Nov 2024 for 21 Dec 2024, deleted from the website on 26 Nov 2024
    vs = [_v("meezan_2024h2", "base", "2024-07-01", "2024-12-31", family="meezan_soc"),
          _v("meezan_2024h2_amend_dec", "addendum", "2024-12-21", "2024-12-31", status="withdrawn",
             family="meezan_soc", base="meezan_2024h2")]
    got = valid_slices(vs, "meezan_soc", _iv("2024-11-20", "2024-12-31"))
    assert _plain(got) == [("2024-11-20", "2024-12-31", ["meezan_2024h2"])]
    assert all("meezan_2024h2_amend_dec" not in s.doc_ids + s.upcoming + s.conflict for s in got)


def test_upcoming_changes_list_is_announced_but_never_a_source():
    vs = load_versions()
    got = valid_slices(vs, "meezan_soc", _iv("2025-12-01", "2025-12-31"))
    assert _plain(got) == [("2025-12-01", "2025-12-31", ["meezan_2025h2"])]
    assert got[0].upcoming == ["meezan_2027h1_changes"]
    in_force = valid_slices(vs, "meezan_soc", _iv("2027-02-01", "2027-02-28"))
    assert _plain(in_force) == [("2027-02-01", "2027-02-28", [])] and in_force[0].upcoming == []


def test_two_bases_claiming_the_same_dates_conflict():
    vs = [_v("bop_2021h2", "base", "2021-07-01", "2021-12-31", family="bop_soc"),
          _v("bop_2021h2_revised", "base", "2021-10-01", "2021-12-31", family="bop_soc")]
    got = valid_slices(vs, "bop_soc", _iv("2021-09-01", "2021-12-31"))
    assert _plain(got) == [("2021-09-01", "2021-09-30", ["bop_2021h2"]),
                           ("2021-10-01", "2021-12-31", ["bop_2021h2_revised", "bop_2021h2"])]
    assert got[0].conflict == [] and got[1].conflict == ["bop_2021h2", "bop_2021h2_revised"]


def test_load_versions_reads_periods_and_links_addenda_to_their_base():
    vs = {v.doc_id: v for v in load_versions()}
    feb = vs["alfalah_2025h1_add_feb"]
    assert (feb.kind, feb.effective_from, feb.effective_to) == ("addendum", date(2025, 2, 1), date(2025, 6, 30))
    assert feb.base_doc_id is None          # the Jan-Jun 2025 base is not in the manifest
    assert vs["meezan_2027h1_changes"].kind == "changes_list" and vs["meezan_2027h1_changes"].status == "upcoming"
    manifest = {"documents": [
        {"id": "alfalah_2025h1", "bank": "Bank Alfalah", "family": "alfalah_soc", "kind": "base",
         "period": "2025-01-01/2025-06-30", "status": "superseded"},
        {"id": "alfalah_2025h1_add_mar", "bank": "Bank Alfalah", "family": "alfalah_soc", "kind": "addendum",
         "period": "2025-03-17/2025-06-30", "status": "superseded"},
    ]}
    assert {v.doc_id: v.base_doc_id for v in load_versions(manifest)} == {
        "alfalah_2025h1": None, "alfalah_2025h1_add_mar": "alfalah_2025h1"}
