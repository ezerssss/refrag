import json
import os
import re
import sys

import anthropic

sys.path += ["../rag/src", "src"]

from ask_model import ask, load_api_key, read_prompt, section_block, title
from build_graph import load_graph
from compare_limits import load_questions
from retrieve import reference_aware
from search import build_index, rank_sections

MODEL = "claude-opus-5-5"
K = 2
M = 3
CHUNKS = "../rag/outputs/chunks.json"
EDGES = "../rag/outputs/references/edges.csv"
PROMPT = "demo/demo_answer_instructions.md"
QUESTIONS = "demo/demo_questions.csv"
SAVED = "demo/demo_answers.json"
OUTPUT = "demo/demo_answers.md"
WAYS = {
    "reference_aware": f"Reference-aware retrieval (top {K} + {M} links)",
    "baseline": f"Baseline (top {K + M})",
}
USAGE_FIELDS = [
    "input_tokens",
    "cache_creation_input_tokens",
    "cache_read_input_tokens",
    "output_tokens",
]


def answer_schema(ids):
    statement = {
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
            "statements": {"type": "array", "items": statement},
            "note": {"type": "string"},
        },
        "required": ["statements", "note"],
        "additionalProperties": False,
    }


def returned_sections(chunks, question, way):
    index = build_index(chunks)
    ranking = [chunk_id for chunk_id, _ in rank_sections(index, question)]

    if way == "baseline":
        return ranking[: K + M]

    outgoing, incoming = load_graph(EDGES)
    return reference_aware(ranking, outgoing, incoming, k=K, m=M)


def message(question, sections, by_id):
    blocks = [section_block(by_id[s]) for s in sections]
    return "\n\n".join(blocks + [f"Question: {question}"])


def load_saved():
    if not os.path.exists(SAVED):
        return {}

    with open(SAVED) as f:
        return json.load(f)


def named_sections(answer, chunk_ids):
    named = {s for statement in answer["statements"] for s in statement["sections"]}
    text = " ".join([s["text"] for s in answer["statements"]] + [answer["note"]])

    return named | {c for c in chunk_ids if re.search(rf"\b{re.escape(c)}\b", text)}


def section_line(section, needed, by_id, from_link):
    label = title(by_id[section])
    line = f"{section} ({label})" if label else section
    notes = ["needed"] * (section in needed) + ["added by a link"] * from_link

    return ", ".join([line] + notes)


def question_block(question, saved, by_id):
    lines = [
        f"## {question['id']}: {question['question']}",
        "",
        f"Group: {question['group']}. Needed sections: {', '.join(question['needed'])}.",
    ]

    for way, way_label in WAYS.items():
        result = saved.get(f"{question['id']} {way}")

        if not result:
            continue

        lines += ["", f"### {way_label}", "", "Sections returned:", ""]
        for i, section in enumerate(result["sections"]):
            from_link = way == "reference_aware" and i >= K
            line = section_line(section, question["needed"], by_id, from_link)
            lines.append(f"- {line}")

        lines += ["", "Answer:", ""]
        lines += [
            f"- {s['text']} [{', '.join(s['sections'])}]"
            for s in result["answer"]["statements"]
        ]

        if result["answer"]["note"]:
            lines += ["", f"Not in these sections: {result['answer']['note']}"]

    return "\n".join(lines)


def write_markdown(saved, questions, by_id):
    answered = sorted({key.split()[0] for key in saved})
    blocks = [question_block(questions[q], saved, by_id) for q in answered]
    header = (
        f"# Demo answers\n\nWritten by {MODEL}, once from the sections that "
        f"reference-aware retrieval returned at the top {K} plus {M} links, both "
        f"directions, and once from the baseline, the top {K + M} sections by cosine "
        f"similarity with no links. The first {K} sections of reference-aware retrieval "
        f"are also the first {K} of the baseline. The answers are not graded."
    )

    with open(OUTPUT, "w") as f:
        f.write("\n\n".join([header] + blocks) + "\n")


def main():
    question_id, way = sys.argv[1], sys.argv[2]

    with open(CHUNKS) as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    questions = {q["id"]: q for q in load_questions(QUESTIONS)}
    question = questions[question_id]

    sections = returned_sections(chunks, question["question"], way)

    client = anthropic.Anthropic(api_key=load_api_key())
    usage = {MODEL: dict.fromkeys(USAGE_FIELDS, 0)}
    answer = ask(
        client,
        MODEL,
        read_prompt(PROMPT),
        message(question["question"], sections, by_id),
        answer_schema(sections),
        usage,
    )

    if answer is None:
        return

    saved = load_saved()
    saved[f"{question_id} {way}"] = {
        "sections": sections,
        "answer": answer,
        "usage": usage[MODEL],
    }

    with open(SAVED, "w") as f:
        json.dump(saved, f, indent=2)

    write_markdown(saved, questions, by_id)

    not_returned = named_sections(answer, by_id) - set(sections)
    print(f"{question_id} {way}: {len(sections)} sections, {usage[MODEL]}")
    print(f"Sections named that were not returned: {sorted(not_returned) or 'none'}")


if __name__ == "__main__":
    main()
