// OWNER: Ali Mazhar (Flow B). Replace the Pending blocks with real views once
// e2.json, e3.json and census.json exist. Contracts: E2Result, E3Result, CensusResult.
import { PageHead, Pending } from "@/components/ui";
import { load } from "@/lib/data";

export default function Alignment() {
  const e2 = load("e2"), e3 = load("e3"), census = load("census");
  return (
    <>
      <PageHead title="E2–E3 · Alignment and change typing" owner="Ali Mazhar · Flow B">
        Are rows, columns and tables matched correctly across versions, and is each change typed correctly by operation and
        impact (N / V / C / A / S)? RQ1 counts how often meaning-changing edits are structural or mis-attributed by a text diff.
      </PageHead>
      {!e2 && <Pending owner="Ali" files={["e2.json"]} contract="E2Result" todo={[
        "Gold alignments on 6 version pairs (≥300 row pairs)",
        "Compare exact match vs Hungarian vs Hungarian + LLM tie-break; precision/recall/F1 per level",
        "Report grey-zone thresholds and how many pairs went to the LLM",
      ]} />}
      {!e3 && <Pending owner="Ali" files={["e3.json"]} contract="E3Result" todo={[
        "≥150 gold changes with operation + impact labels",
        "Change detection F1: text diff (B2 differ) vs structural differ",
        "Impact macro-F1: rules vs API few-shot vs local Qwen3 few-shot; confusion matrix; schema-valid rate",
      ]} />}
      {!census && <Pending owner="Ali" files={["census.json"]} contract="CensusResult" todo={[
        "Census of V/C/A/S changes on 6 real version pairs; share structural or mis-attributed with a 95% Wilson interval",
      ]} />}
    </>
  );
}
