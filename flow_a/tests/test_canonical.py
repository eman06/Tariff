"""Canonical-table rules on small hand-built tables (no PDF needed)."""
from common.schema import Cell, Table
from flow_a.canonical import build_table, label_columns, norm_key, stitch, to_grid


def _table(rows, header_rows=1, tid="d:p1:t0", page=1, spans=()):
    cells = [Cell(row=r, col=c, text=t, is_header=r < header_rows)
             for r, row in enumerate(rows) for c, t in enumerate(row) if t is not None]
    for (r, c, rs) in spans:
        for cell in cells:
            if (cell.row, cell.col) == (r, c):
                cell.row_span = rs
    return Table(table_id=tid, page=page, n_rows=len(rows), n_cols=len(rows[0]), header_rows=header_rows, cells=cells)


def test_spanning_label_is_copied_to_sub_rows():
    t = _table([["Service", "Customer type", "Charge"],
                ["Pay Order", "Customer", "Rs. 300"],
                [None, "Non-customer", "Rs. 350"]], spans=[(1, 0, 2)])
    out = build_table(t, page=None)
    assert out.label_cols == [0, 1]
    assert [r.path for r in out.rows] == [["Pay Order", "Customer"], ["Pay Order", "Non-customer"]]


def test_fill_down_without_span_information():
    t = _table([["Service", "Type", "Charge"],
                ["Pay Order", "Customer", "Rs. 300"],
                ["", "Non-customer", "Rs. 350"]])
    out = build_table(t, page=None)
    assert out.rows[1].key == "pay order > non-customer"


def test_serial_number_column_is_not_a_label():
    g = to_grid(_table([["S.No", "Service", "Charge"], ["1", "Cheque book", "Rs. 500"], ["2", "Pay order", "Rs. 300"]]))
    assert label_columns(g, 1) == [1]


def test_footnote_marker_removed_from_key():
    assert norm_key("Cheque book*") == "cheque book"


def test_row_order_does_not_change_keys():
    a = build_table(_table([["Service", "Charge"], ["A", "Rs. 1"], ["B", "Rs. 2"]]), page=None)
    b = build_table(_table([["Service", "Charge"], ["B", "Rs. 2"], ["A", "Rs. 1"]]), page=None)
    assert {r.key for r in a.rows} == {r.key for r in b.rows}


def test_stitch_marks_continuation_on_next_page():
    p1 = _table([["Service", "Charge"], ["A", "Rs. 1"]], tid="d:p1:t0", page=1)
    p2 = _table([["Service", "Charge"], ["B", "Rs. 2"]], tid="d:p2:t0", page=2)
    out = stitch([p1, p2])
    assert out[1].continued_from == "d:p1:t0"
