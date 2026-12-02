import csv
import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor

import anthropic

sys.path.append("src")

from ask_model import ask, load_api_key, read_prompt, section_block, squash

PASS_MODEL = "claude-sonnet-5-5"
PASS_EFFORT = "low"
ANSWER_MODEL = "claude-opus-5-5"
WORKERS = 24
CHUNKS = "../rag/outputs/chunks.json"
PASS_PROMPT = "dataset/questions/section_pass_instructions.md"
ANSWER_PROMPT = "dataset/questions/answer_instructions.md"
QUESTIONS = "dataset/questions/questions.csv"
OUTPUT = "dataset/questions"
SAVED = "dataset/questions/section_answers"
SAVED_ANSWERS = "dataset/questions/answers.json"

PASS_SCHEMA = {
    "type": "object",
    "properties": {
        "states": {"type": "boolean"},
        "quotes": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["states", "quotes"],
    "additionalProperties": False,
}
USAGE_FIELDS = [
    "input_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
    "output_tokens",
]


def answer_schema(ids):
    part = {
        "type": "object",
        "properties": {
            "text": {"type": "string"},
            "sections": {"type": "array", "items": {"type": "string", "enum": ids}},
        },
        "required": ["text", "sections"],
        "additionalProperties": False,
    }

    return {
        "type": "object",
        "properties": {
            "answerable": {"type": "boolean"},
            "answer": {"type": "string"},
            "parts": {"type": "array", "items": part},
            "note": {"type": "string"},
        },
        "required": ["answerable", "answer", "parts", "note"],
        "additionalProperties": False,
    }


def new_usage(model):
    return {model: dict.fromkeys(USAGE_FIELDS, 0)}


def add_usage(total, usage):
    for model, counts in usage.items():
        for field, count in counts.items():
            total[model][field] += count


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def read_saved(chunk):
    path = f"{SAVED}/{chunk['id']}.json"

    if not os.path.exists(path):
        return {}

    with open(path) as f:
        return json.load(f)


def write_saved(chunk, saved):
    with open(f"{SAVED}/{chunk['id']}.json", "w") as f:
        json.dump(saved, f, indent=1)


def read_answers():
    if not os.path.exists(SAVED_ANSWERS):
        return {}

    with open(SAVED_ANSWERS) as f:
        return json.load(f)


def write_answers(saved):
    with open(SAVED_ANSWERS, "w") as f:
        json.dump(saved, f, indent=1)


def pass_one_section(client, chunk, questions):
    saved = read_saved(chunk)
    usage = new_usage(PASS_MODEL)

    system = [
        {"type": "text", "text": read_prompt(PASS_PROMPT)},
        {
            "type": "text",
            "text": section_block(chunk),
            "cache_control": {"type": "ephemeral"},
        },
    ]

    for question in questions:
        if saved.get(question["question"]) is not None:
            continue

        saved[question["question"]] = ask(
            client,
            PASS_MODEL,
            system,
            question["question"],
            PASS_SCHEMA,
            usage,
            PASS_EFFORT,
        )
        write_saved(chunk, saved)

    print(f"Section pass: {chunk['id']}")

    return saved, usage


def said_yes(answer):
    return answer is None or answer["states"]


def pass_rows(question, chunks, answers):
    rows = []

    for chunk in chunks:
        answer = answers[chunk["id"]][question["question"]]

        if not said_yes(answer):
            continue

        quotes = answer["quotes"] if answer else []
        found = all(squash(q) in squash(chunk["text"]) for q in quotes)

        rows.append(
            {
                "question": question["id"],
                "section": chunk["id"],
                "quotes": " | ".join(quotes),
                "quotes_found": "yes" if found else "no",
                "answered": "yes" if answer else "no",
            }
        )

    return rows


def answer_message(question, rows, by_id):
    blocks = [f"Question: {question['question']}"]

    for row in rows:
        picked = row["quotes"].replace(" | ", "\n- ")
        blocks.append(
            section_block(by_id[row["section"]]) + f"\nWords picked out:\n- {picked}"
        )

    return "\n\n".join(blocks)


def write_answer(client, question, rows, by_id):
    usage = new_usage(ANSWER_MODEL)

    if not rows:
        return None, usage

    system = [{"type": "text", "text": read_prompt(ANSWER_PROMPT)}]
    schema = answer_schema([row["section"] for row in rows])
    answer = ask(
        client,
        ANSWER_MODEL,
        system,
        answer_message(question, rows, by_id),
        schema,
        usage,
    )

    print(f"Answer: {question['id']}")

    return answer, usage


def needed_sections(parts):
    needed = []

    for part in parts:
        if len(part["sections"]) == 1 and part["sections"][0] not in needed:
            needed.append(part["sections"][0])

    return needed


def problems_of(answer, rows):
    if not rows:
        return "no section said yes"

    if answer is None:
        return "no answer from the model"

    if not answer["answerable"]:
        return "not answerable: " + answer["note"]

    problems = []
    shared = sum(len(part["sections"]) > 1 for part in answer["parts"])
    empty = sum(len(part["sections"]) == 0 for part in answer["parts"])

    if shared:
        problems.append(f"{shared} part(s) stated in more than one section")

    if empty:
        problems.append(f"{empty} part(s) with no section")

    return "; ".join(problems)


def group_of(needed):
    if len(needed) == 1:
        return "single-hop"

    if len(needed) > 1:
        return "multi-hop"

    return "none"


def candidate(question, answer, rows):
    parts = answer["parts"] if answer and answer["answerable"] else []
    needed = needed_sections(parts)

    return {
        "id": question["id"],
        "kind": question["kind"],
        "origin": question["origin"],
        "topic": question["topic"],
        "question": question["question"],
        "answer": answer["answer"] if answer else "",
        "needed": " ".join(needed),
        "group": group_of(needed),
        "problem": problems_of(answer, rows),
    }


def part_rows(question, answer):
    if not answer or not answer["answerable"]:
        return []

    return [
        {
            "question": question["id"],
            "part": n,
            "text": part["text"],
            "sections": " ".join(part["sections"]),
            "shared": "yes" if len(part["sections"]) > 1 else "no",
        }
        for n, part in enumerate(answer["parts"], 1)
    ]


def main():
    with open(CHUNKS) as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    questions = read_csv(QUESTIONS)

    if sys.argv[1:]:
        questions = [q for q in questions if q["id"] in sys.argv[1:]]

    client = anthropic.Anthropic(api_key=load_api_key(), max_retries=5)
    usage = {**new_usage(PASS_MODEL), **new_usage(ANSWER_MODEL)}

    os.makedirs(SAVED, exist_ok=True)

    with ThreadPoolExecutor(WORKERS) as pool:
        passed = list(
            pool.map(lambda c: pass_one_section(client, c, questions), chunks)
        )

    answers = {}

    for chunk, (saved, section_usage) in zip(chunks, passed):
        answers[chunk["id"]] = saved
        add_usage(usage, section_usage)

    yes_rows = [pass_rows(q, chunks, answers) for q in questions]

    saved_answers = read_answers()
    missing = [
        (q, rows)
        for q, rows in zip(questions, yes_rows)
        if saved_answers.get(q["question"]) is None
    ]

    with ThreadPoolExecutor(WORKERS) as pool:
        written = list(
            pool.map(lambda qr: write_answer(client, qr[0], qr[1], by_id), missing)
        )

    for (question, _), (answer, answer_usage) in zip(missing, written):
        saved_answers[question["question"]] = answer
        add_usage(usage, answer_usage)

    write_answers(saved_answers)

    final = [saved_answers.get(q["question"]) for q in questions]
    candidates = [
        candidate(q, answer, rows)
        for q, answer, rows in zip(questions, final, yes_rows)
    ]
    parts = [row for q, answer in zip(questions, final) for row in part_rows(q, answer)]

    write_csv(
        f"{OUTPUT}/candidates.csv",
        candidates,
        [
            "id",
            "kind",
            "origin",
            "topic",
            "question",
            "answer",
            "needed",
            "group",
            "problem",
        ],
    )
    write_csv(
        f"{OUTPUT}/answer_parts.csv",
        parts,
        ["question", "part", "text", "sections", "shared"],
    )
    write_csv(
        f"{OUTPUT}/section_pass.csv",
        [row for rows in yes_rows for row in rows],
        ["question", "section", "quotes", "quotes_found", "answered"],
    )

    calls = sum(
        answers[c["id"]].get(q["question"]) is not None
        for c in chunks
        for q in questions
    )

    print()

    for row, rows in zip(candidates, yes_rows):
        print(f"{row['id']} {row['kind']} {row['topic']}")
        print(f"  [{row['group']}: {row['needed']}] {row['question']}")
        print(f"  said yes: {len(rows)} ({' '.join(r['section'] for r in rows)})")
        print(f"  answer: {row['answer']}")

        if row["problem"]:
            print(f"  problem: {row['problem']}")

    for row in parts:
        print(f"{row['question']} part {row['part']} [{row['sections']}] {row['text']}")

    print()
    print(f"Section pass answers: {calls} of {len(questions) * len(chunks)}")
    lost_quotes = sum(r["quotes_found"] == "no" for rows in yes_rows for r in rows)
    print(f"Quotes not found in their section: {lost_quotes}")

    for model, counts in usage.items():
        print(model, counts)


if __name__ == "__main__":
    main()
