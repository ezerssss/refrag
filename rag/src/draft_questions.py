import csv
import json
import os
import random
import re
import sys

import anthropic

from gold_sweep import ask, load_api_key, read_prompt, section_block

MODEL = "claude-opus-5-5"
SEED = 197
ANSWER_KEY = "data/gold_references.csv"
ROUND1_CHECK = "data/round1_check.csv"
ROUND1 = "outputs/questions/round1_candidates.csv"
OUTPUT = "outputs/questions"

SECTION_NUMBER = re.compile(r"\b(sec(tion)?s?\.?|rule)\s*([0-9]+|[ivx]+\b)", re.I)
TWO_ASKS = re.compile(r"\b(and|or|also|plus)\b|;|\?.+\?", re.I)
SHORT_NAMES = [
    "SDT Rules",
    "Anti-Sexual Harassment Code",
    "Privacy Notice",
    "Revised Rules and Regulations",
    "Republic Act",
    "RA 8049",
]
SCHEMA = {
    "type": "object",
    "properties": {
        "natural": {"type": "boolean"},
        "question": {"type": "string"},
        "note": {"type": "string"},
    },
    "required": ["natural", "question", "note"],
    "additionalProperties": False,
}
USAGE_FIELDS = [
    "input_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
    "output_tokens",
]


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def kept_from_round1():
    drafted = {row["id"]: row["question"] for row in read_csv(ROUND1)}
    kept = []

    for row in read_csv(ROUND1_CHECK):
        if not row["id"].startswith("single-") or row["verdict"] == "drop":
            continue

        question = row["question"] or drafted[row["id"]]
        kept.append({"origin": f"round 1 {row['id']}", "question": question})

    return kept


def sections_in(answer_key, chunks, labels):
    ids = {c["id"] for c in chunks}
    found = set()

    for row in answer_key:
        if row["checked"] == "yes" and row["label"] in labels and row["target"] in ids:
            found.update([row["source"], row["target"]])

    return [c for c in chunks if c["id"] in found]


def seed_sections(answer_key, chunks):
    linked = sections_in(answer_key, chunks, ("explicit", "implicit"))
    term = [c for c in sections_in(answer_key, chunks, ("term",)) if c not in linked]

    return linked + random.Random(SEED).sample(term, len(term))


def read_earlier(path):
    if not os.path.exists(path):
        return []

    return read_csv(path)


def seed_message(chunk, questions):
    written = "\n".join(f"- {q['question']}" for q in questions)

    return "\n\n".join(
        [
            f"Questions already written:\n{written}",
            "Section:\n" + section_block(chunk),
        ]
    )


def names_section_or_document(question, document_names):
    if SECTION_NUMBER.search(question):
        return True

    return any(name.lower() in question.lower() for name in document_names)


def problem_with(answer, questions, document_names):
    if answer is None:
        return "no answer from the model"

    if not answer["natural"]:
        return "no natural question: " + answer["note"]

    if names_section_or_document(answer["question"], document_names):
        return "question names a section or a document"

    if answer["question"].lower() in {q["question"].lower() for q in questions}:
        return "same words as a question already written"

    return ""


def draft(seeds, kept, ask_model, document_names):
    questions = list(kept)
    lost = []

    for n, chunk in enumerate(seeds, 1):
        print(f"Seed {n}/{len(seeds)}: {chunk['id']}")

        answer = ask_model(seed_message(chunk, questions))
        problem = problem_with(answer, questions, document_names)

        if problem:
            lost.append({"seed": chunk["id"], "problem": problem})
        else:
            origin = f"seed {chunk['id']}"
            questions.append({"origin": origin, "question": answer["question"]})

    return questions, lost


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    document_names = SHORT_NAMES + sorted(
        {c["document"] for c in chunks if c["part"].startswith("University Policies")}
    )

    written = read_earlier(f"{OUTPUT}/questions.csv")
    lost_before = read_earlier(f"{OUTPUT}/dropped.csv")
    kept = [{"origin": q["origin"], "question": q["question"]} for q in written]

    if not kept:
        kept = kept_from_round1()

    tried = {q["origin"].split()[-1] for q in kept} | {r["seed"] for r in lost_before}
    seeds = [
        c for c in seed_sections(read_csv(ANSWER_KEY), chunks) if c["id"] not in tried
    ]

    if sys.argv[1:]:
        seeds = seeds[: int(sys.argv[1])]

    system = [
        {"type": "text", "text": read_prompt("question_instructions.md")},
        {
            "type": "text",
            "text": "\n\n".join(section_block(c) for c in chunks),
            "cache_control": {"type": "ephemeral"},
        },
    ]

    client = anthropic.Anthropic(api_key=load_api_key(), max_retries=5)
    usage = {MODEL: dict.fromkeys(USAGE_FIELDS, 0)}

    def ask_model(message):
        return ask(client, MODEL, system, message, SCHEMA, usage)

    questions, lost = draft(seeds, kept, ask_model, document_names)
    rows = [{"id": f"q{n:02d}", **q} for n, q in enumerate(questions, 1)]

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(f"{OUTPUT}/questions.csv", rows, ["id", "origin", "question"])
    write_csv(f"{OUTPUT}/dropped.csv", lost_before + lost, ["seed", "problem"])

    print()

    for row in rows:
        print(f"{row['id']} [{row['origin']}] {row['question']}")

    for row in lost:
        print(f"Dropped {row['seed']}: {row['problem']}")

    print()
    print("To read for two asks:")

    for row in rows:
        new = row["question"] not in {q["question"] for q in kept}

        if new and TWO_ASKS.search(row["question"]):
            print(f"  {row['id']} {row['question']}")

    print()
    print(f"Written before: {len(kept)}, new: {len(rows) - len(kept)}")
    print(f"Dropped: {len(lost)}")
    print(MODEL, usage[MODEL])


if __name__ == "__main__":
    main()
