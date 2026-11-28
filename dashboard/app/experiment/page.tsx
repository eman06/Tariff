// OWNER: Umaima (Flow C). Replace the Pending block once experiment.json exists. Contract: ExperimentResult.
import { PageHead, Pending } from "@/components/ui";
import { load } from "@/lib/data";

export default function Experiment() {
  const x = load("experiment");
  return (
    <>
      <PageHead title="RQ2 · B1 vs B2 vs P" owner="Umaima · Flow C">
        Three conditions share the parser output, retriever, generator, prompt and k; only the change information differs.
        Each runs 3 times; each also runs in oracle mode on gold tables and gold changes.
      </PageHead>
      {!x && <Pending owner="Umaima" files={["experiment.json"]} contract="ExperimentResult" todo={[
        "Mean accuracy with 95% CI per condition × question type, pipeline and oracle",
        "McNemar per question and paired bootstrap (10,000) with Holm correction",
        "Error attribution: wrong answers per first failing stage E1–E5",
        "State clearly that 50 questions per type only detect large effects (A3 is a first result)",
      ]} />}
    </>
  );
}
