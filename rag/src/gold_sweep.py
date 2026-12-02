import csv
import html
import json
import math
import os
import random
import re
import sys
from collections import Counter

import anthropic

READER_MODEL = "claude-sonnet-5-5"
EVALUATOR_MODEL = "claude-opus-5-5"
EFFORT = "high"
MAX_TOKENS = 16000
SEED = 197
SECTIONS_TO_READ = 30
QUOTE_LIMIT = 300
CONTEXT = 200
OUTPUT = "outputs/gold"

DOCUMENTS = ["conduct", "ash", "fraternity", "hazing"]
LABELS = ["explicit", "implicit", "term"]
OUTSIDE = re.compile(
    r"Republic Act|R\.A\.|\bRA\s*(No\.\s*)?\d|\bBOR\b"
    r"|Presidential Decree|Executive Order|Memorandum"
)
FAILED = {
    "quote not in source",
    "quote over 300 characters",
    "target not real",
    "target is the source",
}

EVALUATOR_SCHEMA = {
    "type": "object",
    "properties": {
        "is_reference": {"type": "boolean"},
        "target": {"type": "string", "enum": ["right", "wrong", "unsure", "none"]},
        "label": {"type": "string", "enum": LABELS + ["none"]},
        "reason": {"type": "string"},
    },
    "required": ["is_reference", "target", "label", "reason"],
    "additionalProperties": False,
}


def reader_schema(targets):
    record = {
        "type": "object",
        "properties": {
            "quote": {"type": "string"},
            "target_id": {"type": "string", "enum": targets},
            "label": {"type": "string", "enum": LABELS},
            "note": {"type": "string"},
        },
        "required": ["quote", "target_id", "label", "note"],
        "additionalProperties": False,
    }

    return {
        "type": "object",
        "properties": {"records": {"type": "array", "items": record}},
        "required": ["records"],
        "additionalProperties": False,
    }


def load_api_key():
    with open(".env") as f:
        for line in f:
            name, _, value = line.strip().partition("=")

            if name == "ANTHROPIC_API_KEY":
                return value


def read_prompt(name):
    with open(f"prompts/{name}") as f:
        return f.read()


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def title(chunk):
    return " / ".join(part for part in [chunk["chapter"], chunk["heading"]] if part)


def section_block(chunk):
    lines = [f"## {chunk['id']}", f"Document: {chunk['document']}"]

    if chunk["chapter"]:
        lines.append(f"Chapter: {chunk['chapter']}")

    lines += [
        f"Heading: {chunk['heading']}",
        f"Page: {chunk['page']}",
        f"Text: {chunk['text']}",
    ]

    return "\n".join(lines)


def ask(client, model, system, message, schema, usage, effort=EFFORT):
    response = client.messages.create(
        model=model,
        max_tokens=MAX_TOKENS,
        system=system,
        messages=[{"role": "user", "content": message}],
        output_config={
            "effort": effort,
            "format": {"type": "json_schema", "schema": schema},
        },
    )

    for field in usage[model]:
        usage[model][field] += getattr(response.usage, field) or 0

    if response.stop_reason != "end_turn":
        print(f"  no answer from {model}: {response.stop_reason}")
        return None

    return json.loads(next(b.text for b in response.content if b.type == "text"))


def read_all(client, chunks, to_read, usage):
    targets = [c["id"] for c in chunks] + DOCUMENTS + ["unknown"]
    schema = reader_schema(targets)

    system = [
        {"type": "text", "text": read_prompt("reference_definition.md")},
        {"type": "text", "text": read_prompt("reader_instructions.md")},
        {
            "type": "text",
            "text": "\n\n".join(section_block(c) for c in chunks),
            "cache_control": {"type": "ephemeral"},
        },
    ]

    records = []
    not_read = []

    for n, chunk in enumerate(to_read, 1):
        print(f"Reader {n}/{len(to_read)}: {chunk['id']}")

        answer = ask(
            client,
            READER_MODEL,
            system,
            f"Section to read: {chunk['id']}",
            schema,
            usage,
        )

        if answer is None:
            not_read.append(chunk["id"])
            continue

        records += [{"source_id": chunk["id"], **r} for r in answer["records"]]

    return records, not_read


def remove_copies(records):
    kept = {}

    for record in records:
        key = (record["source_id"], record["target_id"], squash(record["quote"]))

        if key not in kept or LABELS.index(record["label"]) < LABELS.index(
            kept[key]["label"]
        ):
            kept[key] = record

    return list(kept.values())


def check_record(record, by_id, targets):
    flags = []

    if squash(record["quote"]) not in squash(by_id[record["source_id"]]["text"]):
        flags.append("quote not in source")

    if len(record["quote"]) > QUOTE_LIMIT:
        flags.append("quote over 300 characters")

    if record["target_id"] not in targets:
        flags.append("target not real")

    if record["target_id"] == record["source_id"]:
        flags.append("target is the source")

    if OUTSIDE.search(record["quote"]):
        flags.append("names an outside document")

    return flags


def evaluator_message(record, by_id, documents):
    source = by_id[record["source_id"]]

    if record["target_id"] in by_id:
        target = "Target section:\n" + section_block(by_id[record["target_id"]])
    else:
        target = (
            f"Target: the whole document {documents[record['target_id']]}"
            f" (id: {record['target_id']})"
        )

    return "\n\n".join(
        [
            f"Quote: {record['quote']}",
            "Source section:\n" + section_block(source),
            target,
        ]
    )


def verdict(record, answer):
    if answer is None:
        return "unsure"

    if not answer["is_reference"]:
        return "not_a_reference"

    if answer["target"] == "wrong":
        return "wrong_target"

    if answer["target"] != "right":
        return "unsure"

    if answer["label"] == record["label"]:
        return "correct"

    return "wrong_label"


def evaluate_all(client, records, by_id, documents, usage):
    system = [
        {"type": "text", "text": read_prompt("reference_definition.md")},
        {
            "type": "text",
            "text": read_prompt("evaluator_instructions.md"),
            "cache_control": {"type": "ephemeral"},
        },
    ]

    to_send = [
        r
        for r in records
        if not FAILED & set(r["flags"]) and r["target_id"] != "unknown"
    ]

    for record in records:
        record["answer"] = None

        if FAILED & set(record["flags"]):
            record["verdict"] = "failed_check"
        elif record["target_id"] == "unknown":
            record["verdict"] = "unsure"

    for n, record in enumerate(to_send, 1):
        print(
            f"Evaluator {n}/{len(to_send)}: {record['source_id']} -> {record['target_id']}"
        )

        record["answer"] = ask(
            client,
            EVALUATOR_MODEL,
            system,
            evaluator_message(record, by_id, documents),
            EVALUATOR_SCHEMA,
            usage,
        )

        record["verdict"] = verdict(record, record["answer"])


def sample_size(group):
    n0 = 1.96 * 1.96 * 0.25 / (0.10 * 0.10)

    if group == 0:
        return 0

    return min(group, math.ceil(n0 / (1 + (n0 - 1) / group)))


def mark_check(rows, rng):
    for row in rows:
        if {row["reader_label"], row["eval_label"]} & {"explicit", "implicit"}:
            row["in_check"] = "all explicit and implicit"

    terms = [row for row in rows if not row["in_check"]]

    for row in rng.sample(terms, sample_size(len(terms))):
        row["in_check"] = "term sample"

    for row in rows:
        row["in_check"] = row["in_check"] or "no"


def context_of(quote, text):
    text = squash(text)
    start = text.find(squash(quote))

    if start < 0:
        return ""

    end = start + len(squash(quote))

    return text[max(0, start - CONTEXT) : end + CONTEXT]


def target_info(target_id, by_id, documents, chunks):
    if target_id in by_id:
        target = by_id[target_id]
        return title(target), target["page"]

    if target_id in documents:
        first = next(c for c in chunks if c["document"] == documents[target_id])
        return documents[target_id], first["page"]

    return "", ""


def review_row(n, record, by_id, documents, chunks):
    source = by_id[record["source_id"]]
    answer = record["answer"] or {}
    target_title, target_page = target_info(
        record["target_id"], by_id, documents, chunks
    )

    return {
        "row": n,
        "source_id": source["id"],
        "source_title": title(source),
        "source_page": source["page"],
        "quote": record["quote"],
        "context": context_of(record["quote"], source["text"]),
        "target_id": record["target_id"],
        "target_title": target_title,
        "target_page": target_page,
        "reader_label": record["label"],
        "reader_note": record["note"],
        "flags": "; ".join(record["flags"]),
        "eval_is_reference": answer.get("is_reference", ""),
        "eval_target": answer.get("target", ""),
        "eval_label": answer.get("label", ""),
        "eval_reason": answer.get("reason", ""),
        "verdict": record["verdict"],
        "in_check": "",
        "ezra_verdict": "",
        "ezra_note": "",
    }


def marked_text(quote, text):
    text = squash(text)
    start = text.find(squash(quote))

    if start < 0:
        return html.escape(text)

    end = start + len(squash(quote))

    return (
        html.escape(text[:start])
        + "<mark>"
        + html.escape(text[start:end])
        + "</mark>"
        + html.escape(text[end:])
    )


def review_block(row, by_id, documents):
    source = by_id[row["source_id"]]

    if row["target_id"] in by_id:
        target = by_id[row["target_id"]]
        target_head = f"{target['id']}, {title(target)}, page {target['page']}"
        target_text = html.escape(target["text"])
    elif row["target_id"] in documents:
        target_head = f"{row['target_id']}, the whole document"
        target_text = html.escape(documents[row["target_id"]])
    else:
        target_head = row["target_id"]
        target_text = "No section named."

    details = [
        f"Reader: {row['reader_label']}",
        f"Evaluator: {row['eval_label'] or '-'}, target {row['eval_target'] or '-'}",
        f"Verdict: {row['verdict']}",
        f"In Ezra's check: {row['in_check']}",
    ]

    notes = [
        f"Flags: {row['flags']}" if row["flags"] else "",
        f"Reader note: {row['reader_note']}" if row["reader_note"] else "",
        f"Evaluator reason: {row['eval_reason']}" if row["eval_reason"] else "",
    ]

    return f"""<section id="row-{row['row']}">
<h2>Row {row['row']}: {row['source_id']} &rarr; {html.escape(row['target_id'])}</h2>
<p>{' | '.join(html.escape(d) for d in details)}</p>
{''.join(f'<p>{html.escape(note)}</p>' for note in notes if note)}
<div class="pair">
<div><h3>{html.escape(f"{source['id']}, {title(source)}, page {source['page']}")}</h3>
<p>{marked_text(row['quote'], source['text'])}</p></div>
<div><h3>{html.escape(target_head)}</h3>
<p>{target_text}</p></div>
</div>
</section>"""


def write_html(path, rows, by_id, documents):
    style = (
        "body{font-family:sans-serif;max-width:1400px;margin:auto;padding:16px}"
        "section{border-top:2px solid #888;padding:8px 0}"
        ".pair{display:flex;gap:16px}.pair>div{flex:1;min-width:0}"
        "mark{background:#ffe066}"
    )

    blocks = "\n".join(review_block(row, by_id, documents) for row in rows)

    with open(path, "w") as f:
        f.write(
            f"<!doctype html>\n<html><head><meta charset='utf-8'>"
            f"<title>Gold review</title><style>{style}</style></head>"
            f"<body>\n{blocks}\n</body></html>\n"
        )


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    documents = {c["id"].split("-")[0]: c["document"] for c in chunks}
    documents = {name: documents[name] for name in DOCUMENTS}
    targets = set(by_id) | set(DOCUMENTS) | {"unknown"}

    to_read = [by_id[i] for i in sys.argv[1:]] or chunks

    client = anthropic.Anthropic(api_key=load_api_key(), max_retries=5)
    fields = [
        "input_tokens",
        "cache_creation_input_tokens",
        "cache_read_input_tokens",
        "output_tokens",
    ]
    usage = {
        model: dict.fromkeys(fields, 0) for model in [READER_MODEL, EVALUATOR_MODEL]
    }

    rng = random.Random(SEED)
    sections_to_read = rng.sample(chunks, SECTIONS_TO_READ)

    found, not_read = read_all(client, chunks, to_read, usage)
    records = remove_copies(found)

    for record in records:
        record["flags"] = check_record(record, by_id, targets)

    evaluate_all(client, records, by_id, documents, usage)

    rows = [
        review_row(n, record, by_id, documents, chunks)
        for n, record in enumerate(records, 1)
    ]
    mark_check(rows, rng)

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(f"{OUTPUT}/gold_review.csv", rows)
    write_html(f"{OUTPUT}/gold_review.html", rows, by_id, documents)
    write_csv(
        f"{OUTPUT}/gold_sections_to_read.csv",
        [
            {"id": c["id"], "title": title(c), "page": c["page"]}
            for c in sections_to_read
        ],
    )

    print()
    print(f"Chunks read: {len(to_read) - len(not_read)} of {len(to_read)}")
    print(f"Chunks with no answer: {not_read}")
    print(f"Records: {len(found)}, after removing copies: {len(records)}")
    print("Per reader label:", dict(Counter(r["reader_label"] for r in rows)))
    print("Per verdict:", dict(Counter(r["verdict"] for r in rows)))
    print("In Ezra's check:", dict(Counter(r["in_check"] for r in rows)))

    for model, counts in usage.items():
        print(model, counts)


if __name__ == "__main__":
    main()
