import csv
import json
import os
import re
import sys

import anthropic

from gold_sweep import ask, load_api_key, read_prompt, section_block

MODEL = "claude-opus-5-5"
ANSWER_KEY = "data/gold_references.csv"
ROUND1_CHECK = "data/round1_check.csv"
ROUND1 = "outputs/questions/round1_candidates.csv"
ROUND2_CHECK = "data/round2_check.csv"
ROUND2 = "outputs/questions/round2_questions.csv"
OUTPUT = "outputs/questions"

ROUND2_LEFT_OUT = ["q59"]
ROUND1_REUSED = [
    "explicit-01",
    "explicit-05",
    "explicit-07",
    "explicit-08",
    "explicit-11",
    "explicit-12",
    "explicit-13",
    "explicit-14",
    "explicit-16",
    "implicit-01",
    "implicit-02",
    "implicit-03",
    "implicit-04",
    "implicit-05",
    "implicit-08",
    "implicit-09",
    "implicit-11",
]
EVERYDAY_PARTS = ["Academic Information", "Support Services and Facilities"]
REFERENCE_TASK = "Write a question that needs both of these sections to answer."
EVERYDAY_TASK = (
    "Write a question a student in this situation would ask that needs this "
    "section and at least one other section to answer."
)

SECTION_NUMBER = re.compile(r"\b(sec(tion)?s?\.?|rule)\s*([0-9]+|[ivx]+\b)", re.I)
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
FIELDS = ["id", "kind", "origin", "topic", "question"]


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read_earlier(path):
    if not os.path.exists(path):
        return []

    return read_csv(path)


def kept_from_round2():
    drafted = {row["id"]: row["question"] for row in read_csv(ROUND2)}
    kept = []

    for row in read_csv(ROUND2_CHECK):
        if row["verdict"] == "drop" or row["id"] in ROUND2_LEFT_OUT:
            continue

        kept.append(
            {
                "kind": "kept",
                "origin": f"round 2 {row['id']}",
                "topic": "",
                "question": drafted[row["id"]],
            }
        )

    return kept


def links_of(answer_key, ids):
    links = []

    for row in answer_key:
        link = f"{row['source']} {row['target']}"
        checked = row["checked"] == "yes" and row["label"] in ("explicit", "implicit")

        if checked and row["target"] in ids and link not in links:
            links.append(link)

    return links


def reused_from_round1(answer_key):
    link_of_row = {row["row"]: f"{row['source']} {row['target']}" for row in answer_key}
    drafted = {row["id"]: row for row in read_csv(ROUND1)}
    checked = {row["id"]: row for row in read_csv(ROUND1_CHECK)}
    reused = []

    for round1_id in ROUND1_REUSED:
        first_row = drafted[round1_id]["answer_key_rows"].split()[0]
        reused.append(
            {
                "kind": "reference",
                "origin": f"round 1 {round1_id}",
                "topic": link_of_row[first_row],
                "question": checked[round1_id]["question"]
                or drafted[round1_id]["question"],
            }
        )

    return reused


def written_list(questions):
    return "Questions already written:\n" + "\n".join(
        f"- {q['question']}" for q in questions
    )


def reference_message(link, by_id, questions):
    sections = [section_block(by_id[i]) for i in link.split()]

    return "\n\n".join([REFERENCE_TASK, *sections, written_list(questions)])


def everyday_message(section_id, by_id, questions):
    section = section_block(by_id[section_id])

    return "\n\n".join([EVERYDAY_TASK, section, written_list(questions)])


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


def draft(topics, questions, ask_model, by_id, document_names):
    lost = []

    for n, (kind, topic) in enumerate(topics, 1):
        print(f"Topic {n}/{len(topics)}: {kind} {topic}")

        if kind == "reference":
            message = reference_message(topic, by_id, questions)
        else:
            message = everyday_message(topic, by_id, questions)

        answer = ask_model(message)
        problem = problem_with(answer, questions, document_names)

        if problem:
            lost.append({"kind": kind, "topic": topic, "problem": problem})
            continue

        questions.append(
            {
                "kind": kind,
                "origin": "new",
                "topic": topic,
                "question": answer["question"],
            }
        )

    return lost


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    answer_key = read_csv(ANSWER_KEY)
    document_names = SHORT_NAMES + sorted(
        {c["document"] for c in chunks if c["part"].startswith("University Policies")}
    )

    questions = [
        {field: row[field] for field in FIELDS[1:]}
        for row in read_earlier(f"{OUTPUT}/questions.csv")
    ]
    lost_before = read_earlier(f"{OUTPUT}/dropped.csv")

    if not questions:
        questions = kept_from_round2() + reused_from_round1(answer_key)

    tried = {q["topic"] for q in questions} | {row["topic"] for row in lost_before}
    references = [link for link in links_of(answer_key, by_id) if link not in tried]
    everyday = [
        c["id"] for c in chunks if c["part"] in EVERYDAY_PARTS and c["id"] not in tried
    ]

    if sys.argv[1:]:
        references = references[: int(sys.argv[1])]
        everyday = everyday[: int(sys.argv[1])]

    topics = [("reference", link) for link in references]
    topics += [("everyday", section_id) for section_id in everyday]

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

    count_before = len(questions)
    lost = draft(topics, questions, ask_model, by_id, document_names)
    rows = [{"id": f"q{n:03d}", **q} for n, q in enumerate(questions, 1)]

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(f"{OUTPUT}/questions.csv", rows, FIELDS)
    write_csv(f"{OUTPUT}/dropped.csv", lost_before + lost, ["kind", "topic", "problem"])

    print()

    for row in rows[count_before:]:
        print(f"{row['id']} [{row['kind']} {row['topic']}] {row['question']}")

    for row in lost:
        print(f"Dropped {row['kind']} {row['topic']}: {row['problem']}")

    print()
    print(f"Written before: {count_before}, new: {len(rows) - count_before}")
    print(f"Dropped: {len(lost)}")
    print(MODEL, usage[MODEL])


if __name__ == "__main__":
    main()
