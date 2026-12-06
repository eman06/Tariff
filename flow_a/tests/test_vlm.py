"""The vision fallback must at least import and turn a model reply into a canonical table
(no API call here)."""
from flow_a import vlm


def test_default_model_is_not_retired():
    assert vlm.MODEL != "gemini-2.5-flash"


def test_vtable_to_table_parses_values():
    vt = vlm.VTable(header_rows=1, rows=[["Service", "Charge"], ["Cheque book", "Rs. 500/-"], ["Pay order"]])
    t = vlm.vtable_to_table("d", 3, 0, vt)
    assert (t.n_rows, t.n_cols, t.header_rows) == (3, 2, 1)
    cell = next(c for c in t.cells if c.text == "Rs. 500/-")
    assert cell.value is not None and cell.value.amount == 500
