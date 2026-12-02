import csv
import json
import sys

import anthropic
import pandas as pd

sys.path.append("src")

from ask_model import ask, load_api_key, read_prompt, section_block
from gold_sweep import DOCUMENTS, EVALUATOR_MODEL, EVALUATOR_SCHEMA, evaluator_message

CHUNKS = "../rag/outputs/chunks.json"
PROMPTS = "dataset/answer_key"
DEFINITION = f"{PROMPTS}/reference_definition_nov28.md"
RECORDS = "dataset/answer_key/gold_review.csv"
EZRA = "data/gold_references.csv"
OUTPUT = "dataset/answer_key/second_opinion.csv"


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def message(record, by_id, documents):
    if record["target_id"] != "unknown":
        return evaluator_message(record, by_id, documents)

    return "\n\n".join(
        [
            f"Quote: {record['quote']}",
            "Source section:\n" + section_block(by_id[record["source_id"]]),
            "Target: unknown. No section or document was named.",
        ]
    )


def model_label(answer):
    if answer is None:
        return ""

    if not answer["is_reference"]:
        return "none"

    return answer["label"]


def result_row(record, answer, ezra):
    answer_fields = answer or {}
    label = model_label(answer)

    return {
        "row": record["row"],
        "source": record["source_id"],
        "target": record["target_id"],
        "is_reference": answer_fields.get("is_reference", ""),
        "label": label,
        "target_right": answer_fields.get("target", ""),
        "reason": answer_fields.get("reason", ""),
        "ezra_label": ezra["label"],
        "ezra_target": ezra["target"],
        "checked": ezra["checked"],
        "labels_agree": "yes" if label == ezra["label"] else "no",
    }


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def print_agreement(rows):
    checked = pd.DataFrame([row for row in rows if row["checked"] == "yes"])

    if checked.empty:
        print("No record that Ezra checked was run.")
        return

    print(
        pd.crosstab(
            checked["ezra_label"],
            checked["label"],
            rownames=["Ezra"],
            colnames=["model"],
            margins=True,
        )
    )

    agree = (checked["labels_agree"] == "yes").sum()
    print(f"Labels agree on {agree} of {len(checked)} records Ezra checked")


def main():
    with open(CHUNKS) as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    documents = {c["id"].split("-")[0]: c["document"] for c in chunks}
    documents = {name: documents[name] for name in DOCUMENTS}

    records = read_csv(RECORDS)
    ezra = {row["row"]: row for row in read_csv(EZRA)}

    if sys.argv[1:]:
        records = [r for r in records if r["row"] in sys.argv[1:]]

    system = [
        {"type": "text", "text": read_prompt(DEFINITION)},
        {
            "type": "text",
            "text": read_prompt(f"{PROMPTS}/evaluator_instructions.md"),
            "cache_control": {"type": "ephemeral"},
        },
    ]

    client = anthropic.Anthropic(api_key=load_api_key(), max_retries=5)
    fields = [
        "input_tokens",
        "cache_creation_input_tokens",
        "cache_read_input_tokens",
        "output_tokens",
    ]
    usage = {EVALUATOR_MODEL: dict.fromkeys(fields, 0)}

    rows = []

    for n, record in enumerate(records, 1):
        print(
            f"Evaluator {n}/{len(records)}: row {record['row']}, "
            f"{record['source_id']} -> {record['target_id']}"
        )

        answer = ask(
            client,
            EVALUATOR_MODEL,
            system,
            message(record, by_id, documents),
            EVALUATOR_SCHEMA,
            usage,
        )

        rows.append(result_row(record, answer, ezra[record["row"]]))

    write_csv(OUTPUT, rows)

    print()
    print(f"Records with no answer: {[r['row'] for r in rows if not r['label']]}")
    print_agreement(rows)
    print(EVALUATOR_MODEL, usage[EVALUATOR_MODEL])


if __name__ == "__main__":
    main()
