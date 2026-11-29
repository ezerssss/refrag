import csv
import json
import os
import random
import re
import sys

import anthropic

from gold_sweep import DOCUMENTS, ask, load_api_key, read_prompt, section_block

MODEL = "claude-opus-5-5"
SEED = 197
SINGLE_HOP = 45
NO_LINK = 10
NO_LINK_TRIES = 30
ANSWER_KEY = "data/gold_references.csv"
OUTPUT = "outputs/questions"

GROUPS = ["single", "explicit", "implicit", "nolink"]
SECTION_NUMBER = re.compile(r"\b(sec(tion)?s?\.?|rule)\s*([0-9]+|[ivx]+\b)", re.I)
SHORT_NAMES = [
    "SDT Rules",
    "Anti-Sexual Harassment Code",
    "Privacy Notice",
    "Revised Rules and Regulations",
    "Republic Act",
    "RA 8049",
]


def answer_schema(ids):
    section = {
        "type": "object",
        "properties": {
            "id": {"type": "string", "enum": ids},
            "adds": {"type": "string"},
        },
        "required": ["id", "adds"],
        "additionalProperties": False,
    }

    return {
        "type": "object",
        "properties": {
            "natural": {"type": "boolean"},
            "question": {"type": "string"},
            "answer": {"type": "string"},
            "sections": {"type": "array", "items": section},
            "note": {"type": "string"},
        },
        "required": ["natural", "question", "answer", "sections", "note"],
        "additionalProperties": False,
    }


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def load_links(answer_key, by_id):
    links = {}

    for row in answer_key:
        if row["checked"] != "yes" or row["label"] not in ("explicit", "implicit"):
            continue

        if row["target"] not in by_id:
            continue

        key = (row["source"], row["target"])
        link = links.setdefault(
            key,
            {
                "source": row["source"],
                "target": row["target"],
                "label": row["label"],
                "rows": [],
                "quotes": [],
            },
        )

        if link["label"] != row["label"]:
            sys.exit(f"Two labels for the link {key}")

        link["rows"].append(row["row"])
        link["quotes"].append(row["quote"])

    return list(links.values())


def sections_of(target, chunks):
    if target in DOCUMENTS:
        return [c["id"] for c in chunks if c["id"].split("-")[0] == target]

    return [target]


def linked_pairs(answer_key, chunks):
    pairs = set()

    for row in answer_key:
        for target in sections_of(row["target"], chunks):
            pairs.add(frozenset([row["source"], target]))

    return pairs


def draw_single_hop(chunks, rng):
    parts = list(dict.fromkeys(c["part"] for c in chunks))
    members = {part: [c for c in chunks if c["part"] == part] for part in parts}
    shares = {part: SINGLE_HOP * len(members[part]) / len(chunks) for part in parts}
    counts = {part: int(shares[part]) for part in parts}

    by_remainder = sorted(
        parts, key=lambda part: shares[part] - counts[part], reverse=True
    )

    for part in by_remainder[: SINGLE_HOP - sum(counts.values())]:
        counts[part] += 1

    return [
        chunk for part in parts for chunk in rng.sample(members[part], counts[part])
    ]


def linked_message(link, by_id):
    quotes = "\n".join(f"- {quote}" for quote in link["quotes"])

    return "\n\n".join(
        [
            "Task: two linked sections",
            f"The words in the first section that refer to the second:\n{quotes}",
            "First section:\n" + section_block(by_id[link["source"]]),
            "Second section:\n" + section_block(by_id[link["target"]]),
        ]
    )


def partner_message(chunk):
    return "\n\n".join(
        ["Task: one section and a partner to find", section_block(chunk)]
    )


def single_message(chunk):
    return "\n\n".join(["Task: one section", section_block(chunk)])


def names_section_or_document(question, document_names):
    if SECTION_NUMBER.search(question):
        return True

    return any(name.lower() in question.lower() for name in document_names)


def problem_with(answer, expected, document_names):
    if answer is None:
        return "no answer from the model"

    if not answer["natural"]:
        return "no natural question: " + answer["note"]

    given = [s["id"] for s in answer["sections"]]

    if expected is not None and sorted(given) != sorted(expected):
        return "needed sections are not the ones of the task: " + " ".join(given)

    if names_section_or_document(answer["question"], document_names):
        return "question names a section or a document"

    return ""


def partner_problem(answer, chunk, pairs):
    given = [s["id"] for s in answer["sections"]]

    if len(given) != 2 or chunk["id"] not in given or len(set(given)) != 2:
        return "needed sections are not the given one and one partner: " + " ".join(
            given
        )

    if frozenset(given) in pairs:
        return "the answer key has a record between the two sections"

    return ""


def candidate(group, answer, link=None):
    return {
        "group": group,
        "kind": "single-hop" if group == "single" else "multi-hop",
        "link": {"single": "", "nolink": "none"}.get(group, group),
        "needed": " ".join(s["id"] for s in answer["sections"]),
        "answer_key_rows": " ".join(link["rows"]) if link else "",
        "question": answer["question"],
        "answer": answer["answer"],
        "what_each_section_adds": " | ".join(
            f"{s['id']}: {s['adds']}" for s in answer["sections"]
        ),
    }


def dropped(group, sections, problem):
    return {"group": group, "sections": " ".join(sections), "problem": problem}


def draft_linked(links, by_id, ask_model, document_names):
    kept, lost = [], []

    for n, link in enumerate(links, 1):
        print(f"Linked {n}/{len(links)}: {link['source']} -> {link['target']}")

        expected = [link["source"], link["target"]]
        answer = ask_model(linked_message(link, by_id))
        problem = problem_with(answer, expected, document_names)

        if problem:
            lost.append(dropped(link["label"], expected, problem))
        else:
            kept.append(candidate(link["label"], answer, link))

    return kept, lost


def draft_no_link(seeds, ask_model, pairs, document_names, wanted):
    kept, lost = [], []

    for n, chunk in enumerate(seeds, 1):
        if len(kept) == wanted:
            break

        print(f"No link {n}: {chunk['id']}")

        answer = ask_model(partner_message(chunk))
        problem = problem_with(answer, None, document_names)

        if not problem:
            problem = partner_problem(answer, chunk, pairs)

        if problem:
            lost.append(dropped("nolink", [chunk["id"]], problem))
        else:
            kept.append(candidate("nolink", answer))

    return kept, lost


def draft_single_hop(drawn, ask_model, document_names):
    kept, lost = [], []

    for n, chunk in enumerate(drawn, 1):
        print(f"Single-hop {n}/{len(drawn)}: {chunk['id']}")

        answer = ask_model(single_message(chunk))
        problem = problem_with(answer, [chunk["id"]], document_names)

        if problem:
            lost.append(dropped("single", [chunk["id"]], problem))
        else:
            kept.append(candidate("single", answer))

    return kept, lost


def number_and_order(candidates, rng):
    rows = []

    for group in GROUPS:
        members = [c for c in candidates if c["group"] == group]
        order = rng.sample(range(1, len(members) + 1), len(members))

        for n, (member, position) in enumerate(zip(members, order), 1):
            row = {"id": f"{group}-{n:02d}", **member, "order": position}
            del row["group"]
            rows.append(row)

    return rows


def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    trial = sys.argv[1:] == ["trial"]

    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    answer_key = read_csv(ANSWER_KEY)
    document_names = SHORT_NAMES + sorted(
        {c["document"] for c in chunks if c["part"].startswith("University Policies")}
    )

    links = load_links(answer_key, by_id)
    explicit = [link for link in links if link["label"] == "explicit"]
    implicit = [link for link in links if link["label"] == "implicit"]
    pairs = linked_pairs(answer_key, chunks)

    rng = random.Random(SEED)
    drawn = draw_single_hop(chunks, rng)
    seeds = rng.sample(chunks, NO_LINK_TRIES)

    if trial:
        explicit, implicit, drawn, seeds = explicit[:1], [], drawn[:1], seeds[:1]

    system = [
        {"type": "text", "text": read_prompt("question_instructions.md")},
        {
            "type": "text",
            "text": "\n\n".join(section_block(c) for c in chunks),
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
    usage = {MODEL: dict.fromkeys(fields, 0)}
    schema = answer_schema(list(by_id))

    def ask_model(message):
        return ask(client, MODEL, system, message, schema, usage)

    linked, linked_lost = draft_linked(
        explicit + implicit, by_id, ask_model, document_names
    )
    no_link, no_link_lost = draft_no_link(
        seeds, ask_model, pairs, document_names, 1 if trial else NO_LINK
    )
    single, single_lost = draft_single_hop(drawn, ask_model, document_names)

    rows = number_and_order(single + linked + no_link, random.Random(SEED))
    lost = single_lost + linked_lost + no_link_lost

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(
        f"{OUTPUT}/candidates.csv",
        rows,
        [
            "id",
            "kind",
            "link",
            "needed",
            "answer_key_rows",
            "question",
            "answer",
            "what_each_section_adds",
            "order",
        ],
    )
    write_csv(f"{OUTPUT}/dropped.csv", lost, ["group", "sections", "problem"])

    print()

    for row in rows:
        print(f"{row['id']} [{row['needed']}] {row['question']}")
        print(f"  answer: {row['answer']}")
        print(f"  adds: {row['what_each_section_adds']}")

    for row in lost:
        print(f"Dropped {row['group']} [{row['sections']}]: {row['problem']}")

    kept = {group: sum(r["id"].startswith(group) for r in rows) for group in GROUPS}

    print()
    print(f"Kept per group: {kept}")
    print(f"Dropped: {len(lost)}")
    print(MODEL, usage[MODEL])


if __name__ == "__main__":
    main()
