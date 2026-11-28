from flow_c.contracts import Answer, CellDoc
from flow_c.verify import doc_of, same_value, verify

NEW = "meezan_2026h1"
OLD = "meezan_2025h2"


def _cell(doc, r, value):
    tid = f"{doc}:p3:t1"
    return CellDoc(cell_id=f"{tid}:r{r}:c2", doc_id=doc, family="meezan_soc", page=3, table_id=tid,
                   row_path=["Cards", "Annual fee"], column="Charge", value_text=value)


CELLS = {c.cell_id: c for c in [_cell(NEW, 4, "Rs. 2,800/- (Per annum)"), _cell(OLD, 4, "Rs. 2,500/- (Per annum)"),
                                _cell(NEW, 5, "As per agreement")]}
C_NEW, C_OLD, C_TEXT = list(CELLS)


def _ans(**kw):
    base = dict(question="q", condition="P", value_text="PKR 2,800 per annum", version_used=NEW, cited_cells=[C_NEW])
    return Answer(**{**base, **kw})


def test_doc_of_reads_the_id_prefix():
    assert doc_of(C_NEW) == NEW


def test_matching_value_is_verified():
    a = verify(_ans(), CELLS, [NEW])
    assert a.verified and not a.abstained and C_NEW in a.verify_note


def test_model_abstention_passes_through():
    a = verify(_ans(abstained=True, abstain_reason="ambiguous"), CELLS, [NEW])
    assert a.abstained and not a.verified and a.abstain_reason == "ambiguous"


def test_no_citation_fails():
    a = verify(_ans(cited_cells=[]), CELLS, [NEW])
    assert a.abstained and not a.verified and "no cell cited" in a.verify_note


def test_unknown_cell_fails():
    a = verify(_ans(cited_cells=[f"{NEW}:p9:t1:r1:c1"]), CELLS, [NEW])
    assert a.abstained and "not in the index" in a.verify_note


def test_cell_from_invalid_version_fails():
    a = verify(_ans(cited_cells=[C_NEW, C_OLD]), CELLS, [NEW])
    assert a.abstained and "not valid for the period" in a.verify_note


def test_version_used_outside_slices_fails():
    a = verify(_ans(version_used=OLD, cited_cells=[C_OLD], value_text="Rs. 2,500/-"), CELLS, [NEW])
    assert a.abstained and "not valid for the period" in a.verify_note
    a = verify(_ans(version_used=None), CELLS, [NEW])
    assert a.abstained and "version_used None" in a.verify_note


def test_no_cited_cell_in_version_used_fails():
    a = verify(_ans(version_used=NEW, cited_cells=[C_OLD], value_text="Rs. 2,500/-"), CELLS, [NEW, OLD])
    assert a.abstained and "no cited cell belongs" in a.verify_note


def test_missing_value_fails():
    a = verify(_ans(value_text=None), CELLS, [NEW])
    assert a.abstained and "no value" in a.verify_note


def test_wrong_value_fails():
    a = verify(_ans(value_text="Rs. 2,500 per annum"), CELLS, [NEW])
    assert a.abstained and not a.verified and "does not match" in a.verify_note
    assert "failed the citation check" in a.abstain_reason


def test_two_versions_cited_value_from_version_used():
    a = verify(_ans(cited_cells=[C_OLD, C_NEW]), CELLS, [NEW, OLD])
    assert a.verified


def test_without_slice_docs_only_ids_and_values_are_checked():
    assert verify(_ans(cited_cells=[C_OLD, C_NEW]), CELLS).verified


def test_same_value_compares_parsed_numbers_and_text():
    assert same_value("Rs. 2,800/-", "PKR 2800")
    assert not same_value("Rs. 2,800/-", "2800")                      # currency differs
    assert not same_value("0.18%, minimum Rs. 2,500/-", "0.18%")      # bounds differ
    assert same_value("As per  Agreement", "as per agreement")
    assert not same_value("As per agreement", "On request")
    a = verify(_ans(cited_cells=[C_TEXT], value_text="as per agreement"), CELLS, [NEW])
    assert a.verified
