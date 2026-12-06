"""Cohen's kappa between the two question checkers (labelling protocol step 3).

    python -m flow_c.questions.kappa                       # check_umaima.json vs check_ali.json
    python -m flow_c.questions.kappa --a umaima --b eman

Computed on the sampled items both checkers have answered, on `qtype` and on `keep`, with flow_c.stats.cohen_kappa,
BEFORE any discussion. Writes flow_c/questions/kappa.json; report_c.py copies it into dashboard/data/experiment.json
as `question_kappa`. Until every sampled item is answered in both sheets the status is "pending" and no kappa is given.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

from flow_c.stats import cohen_kappa

HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "check_sample.json"
OUT = HERE / "kappa.json"
QTYPES = {"structure_only", "text_visible", "control"}


def _answers(path: Path) -> tuple[str, dict]:
    if not path.exists():
        return "", {}
    d = json.loads(path.read_text(encoding="utf-8"))
    done = {it["qid"]: it for it in d["items"] if it.get("qtype") in QTYPES and isinstance(it.get("keep"), bool)}
    return d.get("checker", path.stem), done


def compute(a: str = "umaima", b: str = "ali") -> dict:
    sample = json.loads(SAMPLE.read_text(encoding="utf-8"))["qids"] if SAMPLE.exists() else []
    name_a, ans_a = _answers(HERE / f"check_{a}.json")
    name_b, ans_b = _answers(HERE / f"check_{b}.json")
    res = {"status": "pending", "sample_size": len(sample), "checkers": [n for n in (name_a, name_b) if n],
           "answered": {a: sum(q in ans_a for q in sample), b: sum(q in ans_b for q in sample)},
           "n": 0, "qtype_kappa": None, "keep_kappa": None,
           "computed": datetime.now(timezone.utc).isoformat(timespec="seconds")}
    if not sample or any(q not in ans_a or q not in ans_b for q in sample):
        return res
    xa = [ans_a[q] for q in sample]
    xb = [ans_b[q] for q in sample]
    res.update(status="complete", n=len(sample),
               qtype_kappa=round(cohen_kappa([x["qtype"] for x in xa], [x["qtype"] for x in xb]), 4),
               keep_kappa=round(cohen_kappa([x["keep"] for x in xa], [x["keep"] for x in xb]), 4),
               qtype_agreement=round(sum(p["qtype"] == r["qtype"] for p, r in zip(xa, xb)) / len(sample), 4),
               keep_agreement=round(sum(p["keep"] == r["keep"] for p, r in zip(xa, xb)) / len(sample), 4),
               disagreements=[q for q, p, r in zip(sample, xa, xb) if p["qtype"] != r["qtype"] or p["keep"] != r["keep"]])
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", default="umaima")
    ap.add_argument("--b", default="ali")
    args = ap.parse_args()
    res = compute(args.a, args.b)
    OUT.write_text(json.dumps(res, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    if res["status"] == "pending":
        print(f"pending: {res['answered']} of {res['sample_size']} sampled items answered; wrote {OUT.name}")
    else:
        print(f"kappa (n={res['n']}): qtype {res['qtype_kappa']}, keep {res['keep_kappa']}; "
              f"{len(res['disagreements'])} items to discuss; wrote {OUT.name}")


if __name__ == "__main__":
    main()
