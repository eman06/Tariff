"""Cell index (gold and canonical) and the hybrid retriever, with no model downloads or network."""
import json
import sys

import pytest

from common.schema import CanonicalDocument, Cell, Row, Table
from flow_c import index
from flow_c.contracts import CellDoc
from flow_c.retrieve import RRF_K, Retriever

# grids copied from gold/pages/alfalah_2025h2_p015.json and meezan_2027h1_changes_p001.json
ALFALAH_P15 = [["3. Import Collection/Contract Bills", "", ""],
               ["3.a) Handling Charges", "Rs. 1,250/- (flat) in addition to correspondent charges as realised.", "PL52314"],
               ["3.b) Returned Unpaid", "Rs. 1800/- per case in addition to correspondent bank charges.", "55517"],
               ["4. Import on Consignment Basis", "", ""],
               ["4.b) Handling Charges", "Rs. 1,200/-", "PL52314"]]
MEEZAN_CHANGES = [["Changes in Upcoming Schedule of Charges (January-June-2027)", "", "", ""],
                  ["Segment Name", "Description", "Existing Charges", "Revised Charges"],
                  ["A-Import", "Letter of Credit (Minimum charges)", "Minimum charges 1,875/-", "Minimum charges 2,325/-"],
                  ["", "Amendment to Contract registration", "Rs.1,200/- (Flat)", "Rs.1,500/- (Flat)"]]
ALFALAH_FEB = [["S#", "Section", "Charge Type", "To Accounts", "Existing Current Fee", "Proposed Fee", "Page No."],
               ["", "K. Digital Channels", "15) Cash Deposit Machine Charges", "Bank Alfalah Accounts", "Free", "Free", ""],
               ["1", "", "", "Other Bank Accounts", "Up to Amount 10,000 - Fee: Rs. 100",
                "Up to Amount 10,000 - Fee: Rs. 120 + FED", "51"]]


@pytest.fixture
def gold_dir(tmp_path, monkeypatch):
    for doc, page, grid in [("alfalah_2025h2", 15, ALFALAH_P15), ("meezan_2027h1_changes", 1, MEEZAN_CHANGES),
                            ("alfalah_2025h1_add_feb", 1, ALFALAH_FEB)]:
        (tmp_path / f"{doc}_p{page:03d}.json").write_text(
            json.dumps({"doc_id": doc, "page": page, "tables": [{"rows": grid}]}), encoding="utf-8")
    monkeypatch.setattr(index, "GOLD_PAGES", tmp_path)
    return tmp_path


def test_gold_section_rows_become_the_first_path_element(gold_dir):
    cells = {c.cell_id: c for c in index.build_cells("gold")}
    c = cells["alfalah_2025h2:p15:t0:r1:c1"]
    assert c.row_path == ["3. Import Collection/Contract Bills", "3.a) Handling Charges"]
    assert (c.family, c.page, c.table_id, c.column) == ("alfalah_soc", 15, "alfalah_2025h2:p15:t0", "")
    assert c.value.kind == "amount" and c.value.amount == 1250
    assert cells["alfalah_2025h2:p15:t0:r4:c1"].row_path == ["4. Import on Consignment Basis", "4.b) Handling Charges"]
    assert not any(k.endswith(":c2") for k in cells if k.startswith("alfalah_2025h2"))   # GL code column


def test_gold_header_row_names_columns_and_title_row_is_skipped(gold_dir):
    cells = {c.cell_id: c for c in index.build_cells("gold")}
    old, new = cells["meezan_2027h1_changes:p1:t0:r3:c2"], cells["meezan_2027h1_changes:p1:t0:r3:c3"]
    assert old.row_path == ["A-Import", "Amendment to Contract registration"]     # segment filled down
    assert (old.column, new.column) == ("Existing Charges", "Revised Charges")
    assert new.text() == "A-Import › Amendment to Contract registration | Revised Charges | Rs.1,500/- (Flat)"
    assert not any(":r0:" in k or ":r1:" in k for k in cells if k.startswith("meezan"))


def test_gold_serial_and_page_number_columns_are_not_values(gold_dir):
    feb = [c for c in index.build_cells("gold") if c.doc_id == "alfalah_2025h1_add_feb"]
    assert sorted({c.column for c in feb}) == ["Existing Current Fee", "Proposed Fee"]
    assert feb[-1].row_path == ["K. Digital Channels", "15) Cash Deposit Machine Charges", "Other Bank Accounts"]


def test_real_gold_pages_index_with_manifest_families():
    cells = index.build_cells("gold")
    assert cells and all(c.family.endswith("_soc") for c in cells)
    assert all(c.cell_id.startswith(c.table_id + ":r") and c.table_id.startswith(f"{c.doc_id}:p{c.page}:t")
               for c in cells)
    assert len({c.cell_id for c in cells}) == len(cells)


def test_canonical_uses_row_paths_and_header_rows(tmp_path, monkeypatch):
    rows = [["Service", "Customer", "Non-customer"], ["Pay Order", "Rs. 300", "Rs. 350"]]
    t = Table(table_id="meezan_2025h2:p3:t0", page=3, n_rows=2, n_cols=3, header_rows=1, label_cols=[0],
              cells=[Cell(row=r, col=c, text=x) for r, row in enumerate(rows) for c, x in enumerate(row)],
              rows=[Row(row=1, path=["Remittances", "Pay Order"], key="remittances > pay order")])
    doc = CanonicalDocument(doc_id="meezan_2025h2", parser="pymupdf", parser_version="test", n_pages=3, tables=[t])
    (tmp_path / "meezan_2025h2.pymupdf.json").write_text(doc.model_dump_json(), encoding="utf-8")
    monkeypatch.setattr(index, "CANON", tmp_path)
    cells = index.build_cells("canonical", parser="pymupdf")
    assert [(c.cell_id, c.row_path, c.column, c.value.amount) for c in cells] == [
        ("meezan_2025h2:p3:t0:r1:c1", ["Remittances", "Pay Order"], "Customer", 300.0),
        ("meezan_2025h2:p3:t0:r1:c2", ["Remittances", "Pay Order"], "Non-customer", 350.0)]


def _cell(doc, n, path, column, value):
    tid = f"{doc}:p1:t0"
    return CellDoc(cell_id=f"{tid}:r{n}:c1", doc_id=doc, family="x_soc", page=1, table_id=tid,
                   row_path=path, column=column, value_text=value)


CELLS = [
    _cell("v1", 1, ["Remittances", "Pay Order"], "Non-customer", "Rs. 350"),
    _cell("v1", 2, ["Remittances", "Demand Draft"], "Customer", "Rs. 300"),
    _cell("v1", 3, ["Accounts", "Cheque book issuance"], "Per leaf", "Rs. 20"),
    _cell("v2", 1, ["Remittances", "Pay Order"], "Non-customer", "Rs. 400"),
    _cell("v2", 2, ["Accounts", "Account maintenance fee"], "Current account", "Rs. 1,000 per annum"),
]


@pytest.fixture(params=["rank_bm25", "builtin"])
def retriever(request, monkeypatch):
    if request.param == "builtin":
        monkeypatch.setitem(sys.modules, "rank_bm25", None)      # import fails, as on CI
    else:
        pytest.importorskip("rank_bm25")
    r = Retriever(CELLS, dense="tfidf")
    assert r.bm25_backend == request.param
    return r


@pytest.mark.parametrize("mode", ["bm25", "dense", "hybrid"])
def test_every_mode_finds_the_matching_row(retriever, mode):
    hits = retriever.search("pay order charges for non-customer", k=3, mode=mode)
    assert [h.rank for h in hits] == list(range(1, len(hits) + 1))
    assert {h.cell.row_path[-1] for h in hits[:2]} == {"Pay Order"}
    if mode != "bm25":
        assert retriever.dense_backend == "char3-tfidf"


def test_allowed_docs_is_a_hard_filter(retriever):
    hits = retriever.search("pay order non-customer", k=5, allowed_docs=["v2"])
    assert hits and all(h.cell.doc_id == "v2" for h in hits)
    assert hits[0].cell.value_text == "Rs. 400"
    assert retriever.search("pay order", allowed_docs=[]) == []
    assert retriever.search("pay order", allowed_docs=["not_a_doc"]) == []


def test_hybrid_scores_are_reciprocal_rank_fusion(retriever):
    q = "cheque book leaf"
    bm25 = [h.cell.cell_id for h in retriever.search(q, k=10, mode="bm25")]
    dense = [h.cell.cell_id for h in retriever.search(q, k=10, mode="dense")]
    for h in retriever.search(q, k=10, mode="hybrid"):
        want = sum(1 / (RRF_K + lst.index(h.cell.cell_id) + 1) for lst in (bm25, dense) if h.cell.cell_id in lst)
        assert h.score == pytest.approx(want)
    assert retriever.search(q, k=1)[0].cell.row_path[-1] == "Cheque book issuance"


def test_empty_index_and_bad_mode():
    assert Retriever([], dense="tfidf").search("anything") == []
    with pytest.raises(ValueError):
        Retriever(CELLS, dense="tfidf").search("x", mode="sparse")
