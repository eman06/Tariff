"""PDF evidence for checking questions: one self-contained HTML page with the PDF page of every gold cell.

    python -m flow_c.questions.evidence --sheet check_umaima.json --out evidence_umaima.html
    python -m flow_c.questions.evidence --qids test:alfalah_2025h2__2026h1:097 --out one.html

For each item: the question, today, the gold cells (doc, page, row, column, cell text), gold version and value, and
the rendered PDF page (data/raw/<doc>.pdf) with the cell text highlighted where PyMuPDF can find it on the page
(a yellow box; no box means the text could not be located, check the page by eye). It shows only what the check
sheet shows: never the generator's qtype or gold_changed, and never another checker's answers.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
from pathlib import Path

import pymupdf

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
DPI = 110


def _items(sheet: str | None, qids: list[str] | None) -> list[dict]:
    if sheet:
        return json.loads((HERE / sheet).read_text(encoding="utf-8"))["items"]
    from flow_c.questions.check_sheets import QA
    from flow_c.index import build_cells
    qs = {q["qid"]: q for q in json.loads(QA.read_text(encoding="utf-8"))}
    cells = {c.cell_id: c for c in build_cells(source="canonical")}
    out = []
    for qid in qids:
        q = qs[qid]
        out.append({"qid": qid, "question": q["question"], "today": q["today"], "pair": qid.split(":")[1],
                    "gold_version": q.get("gold_version"), "gold_value_text": q.get("gold_value_text"),
                    "gold_cells": [{"cell_id": c, "doc": c.split(":", 1)[0], "page": int(c.split(":p", 1)[1].split(":")[0]),
                                    "row": " › ".join(cells[c].row_path) if c in cells else None,
                                    "column": cells[c].column if c in cells else None,
                                    "cell_text": cells[c].value_text if c in cells else None} for c in q["gold_cells"]]})
    return out


def _render(doc: str, page: int, text: str | None, cache: dict) -> tuple[str, bool]:
    if doc not in cache:
        cache[doc] = pymupdf.open(RAW / f"{doc}.pdf")
    pg = cache[doc][page - 1]
    found = False
    if text:
        words = " ".join(text.split())
        for probe in (words[:40], words[:25], words[:15]):
            rects = pg.search_for(probe) if probe.strip() else []
            if rects:
                for r in rects[:3]:
                    a = pg.add_rect_annot(r + (-2, -2, 2, 2))
                    a.set_colors(stroke=(0.95, 0.75, 0), fill=(1, 0.95, 0.4))
                    a.set_opacity(0.45)
                    a.update()
                found = True
                break
    png = pg.get_pixmap(dpi=DPI, annots=True).tobytes("png")
    for a in list(pg.annots() or []):
        pg.delete_annot(a)
    return base64.b64encode(png).decode(), found


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet")
    ap.add_argument("--qids", nargs="+")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    items = _items(a.sheet, a.qids)
    cache: dict = {}
    parts, located, total = [], 0, 0
    for i, it in enumerate(items, 1):
        rows = []
        for g in it["gold_cells"]:
            img, ok = _render(g["doc"], g["page"], g.get("cell_text"), cache)
            total += 1
            located += ok
            rows.append(f"""<div class="cell"><div class="meta"><b>{html.escape(g['doc'])}</b>, page {g['page']}
              <span class="{'ok' if ok else 'miss'}">{'highlighted' if ok else 'text not located: find it by eye'}</span><br>
              row: {html.escape(g.get('row') or '?')}<br>column: {html.escape(g.get('column') or '(none)')}<br>
              cell text: <code>{html.escape(g.get('cell_text') or '?')}</code><br><span class="id">{html.escape(g['cell_id'])}</span></div>
              <img src="data:image/png;base64,{img}" alt="{html.escape(g['doc'])} page {g['page']}"></div>""")
        parts.append(f"""<section id="q{i}"><h2>{i}. {html.escape(it['question'])}</h2>
          <p class="meta">{html.escape(it['qid'])} · asked on {it['today']} · pair {html.escape(it['pair'])} ·
          gold version <b>{html.escape(str(it.get('gold_version')))}</b> · gold value <code>{html.escape(str(it.get('gold_value_text')))}</code></p>
          {''.join(rows)}</section>""")
    nav = " ".join(f'<a href="#q{i}">{i}</a>' for i in range(1, len(items) + 1))
    a.out.write_text(f"""<!DOCTYPE html><html><head><meta charset="utf-8"><title>Question check evidence</title>
<style>body{{font:14px/1.45 system-ui,sans-serif;max-width:1100px;margin:0 auto;padding:16px;color:#222}}
section{{border-top:2px solid #ddd;padding:12px 0}} h2{{font-size:17px;margin:4px 0}} .meta{{color:#555}}
.cell{{margin:10px 0}} img{{max-width:100%;border:1px solid #ccc}} code{{background:#f4f4f4;padding:1px 4px}}
.ok{{color:#2a7a2a}} .miss{{color:#b5530b;font-weight:600}} .id{{color:#999;font-size:12px}} nav a{{margin-right:6px}}</style></head>
<body><h1>Question check evidence ({len(items)} items)</h1>
<p>Fill in your check sheet yourself for each item: qtype, value_ok, version_ok, cells_ok, keep, comment. This page shows
the PDF only; it gives no suggested answers.</p><nav>{nav}</nav>{''.join(parts)}</body></html>""", encoding="utf-8")
    print(f"wrote {a.out}: {len(items)} items, {located}/{total} gold cells highlighted on the page")


if __name__ == "__main__":
    main()
