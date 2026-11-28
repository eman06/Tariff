// OWNER: Umaima (Flow C). Replace the Pending blocks with real views once
// parser.json, e4.json and e5.json exist. Contracts: ParserResult, E4Result, E5Result.
import { PageHead, Pending } from "@/components/ui";
import { load } from "@/lib/data";

export default function QA() {
  const parser = load("parser"), e4 = load("e4"), e5 = load("e5");
  return (
    <>
      <PageHead title="E4–E5 · Retrieval and answers" owner="Umaima · Flow C">
        Does retrieval return the right cell from the version valid on the question&rsquo;s date, and are the answers correct,
        correctly dated and correctly cited under conditions B1, B2 and P?
      </PageHead>
      {!parser && <Pending owner="Umaima" files={["parser.json"]} contract="ParserResult" todo={[
        "≥50 questions with gold slots (service, customer type, date interval)",
        "Regex date rules vs LLM extraction + code resolver: slot exact match, interval exact match",
      ]} />}
      {!e4 && <Pending owner="Umaima" files={["e4.json"]} contract="E4Result" todo={[
        "Recall@5, MRR and correct-version@5 with and without the date filter",
      ]} />}
      {!e5 && <Pending owner="Umaima" files={["e5.json"]} contract="E5Result" todo={[
        "150 test questions (50 structure-only, 50 text-visible, 50 control)",
        "Per condition B1/B2/P and question type: accuracy, correct version, date, citation, unsupported-claim, abstention, false-change rate",
      ]} />}
    </>
  );
}
