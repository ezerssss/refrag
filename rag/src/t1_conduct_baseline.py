import csv
import json
import re
from itertools import groupby

import pymupdf
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import AutoTokenizer

PDF = "data/upv-student-handbook-for-ay-2024-2025.pdf"
MODEL = "BAAI/bge-small-en-v1.5"
FIRST_PAGE, LAST_PAGE = 84, 95
END = "Special Power as Regards Student Discipline"
MAX_TOKENS = 512
K = 5

QUESTIONS = [
    "What is the penalty for cheating in an exam?",
    "What happens to a student caught gambling on campus?",
    "How long is the suspension for bringing a knife to the university?",
    "What is the punishment for drinking alcohol inside a dormitory?",
    "What penalty does a student get for damaging university property?",
    "What will happen if i bring shabu in the university?",
    "what happens if i got caught cheating during an exam?",
    "i got caught gambling with my friends, are we in big trouble?",
    "is it okay to bring a knife to school?",
    "me and my friends were drinking beer in the university dorm, is that okay?",
    "whats the penalty for damaging university property",
    "what will happen if I got caught with bringing shabu inside school?",
]
NEEDED = ["conduct-2", "conduct-25"]

FOOTER = re.compile(
    r"STUDENT HANDBOOK \| \d+|\d+ \| UNIVERSITY OF THE PHILIPPINES VISAYAS|_+"
)
SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*")


def read_rows(handbook):
    for page in range(FIRST_PAGE, LAST_PAGE + 1):
        lines = [
            line
            for block in handbook[page].get_text("dict")["blocks"]
            for line in block.get("lines", [])
        ]

        for _, row in groupby(lines, key=lambda line: round(line["bbox"][3])):
            row = list(row)

            text = " ".join(
                "".join(s["text"] for s in line["spans"]).strip() for line in row
            ).strip()

            if text and not FOOTER.fullmatch(text):
                yield text, max(
                    s["size"]
                    for line in row
                    for s in line["spans"]
                    if s["text"].strip()
                )


def read_sections(handbook):
    sections, footnotes = [], []

    previous_is_footnote = False

    for text, size in read_rows(handbook):
        label = SECTION_LABEL.match(text)

        if not sections and not label:
            continue

        if text.startswith(END):
            break

        is_footnote = size < 10
        if is_footnote:
            if previous_is_footnote and not text.startswith("*"):
                footnotes[-1]["footnote"] += " " + text
            else:
                footnotes.append({"falls_in": sections[-1]["id"], "footnote": text})
        elif label:
            sections.append(
                {"id": f"conduct-{label.group(1)}", "lines": [text[label.end() :]]}
            )
        else:
            sections[-1]["lines"].append(text)

        previous_is_footnote = is_footnote

    return sections, footnotes


def heading_of(text):
    match = re.match(r"([^.*]+)[.*]", text)

    if match and len(match.group(1).split()) <= 10:
        return match.group(1).strip()

    return ""


def build_index(chunks):
    embeddings = HuggingFaceEmbeddings(
        model_name=MODEL, encode_kwargs={"normalize_embeddings": True}
    )

    return FAISS.from_texts(
        [c["text"] for c in chunks],
        embeddings,
        metadatas=[{"id": c["id"]} for c in chunks],
        distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT,
    )


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    chunks = []
    sections, footnotes = read_sections(pymupdf.open(PDF))

    for section in sections:
        text = re.sub(r"\s+", " ", " ".join(section["lines"])).strip()
        chunk = {
            "id": section["id"],
            "heading": heading_of(text),
            "text": text,
            "tokens": len(tokenizer.encode(text, verbose=False)),
        }
        chunks.append(chunk)

    long_sections = [
        {"id": c["id"], "heading": c["heading"], "tokens": c["tokens"]}
        for c in chunks
        if c["tokens"] > MAX_TOKENS
    ]

    with open("outputs/chunks_conduct.json", "w") as f:
        json.dump(chunks, f, indent=2)

    write_csv("outputs/t1_footnotes.csv", footnotes)
    write_csv("outputs/t1_long_sections.csv", long_sections)

    index = build_index(chunks)

    rows = []
    for question in QUESTIONS:
        ranking = [
            doc.metadata["id"]
            for doc, _ in index.similarity_search_with_score(question, k=len(chunks))
        ]

        row = {"question": question, "top5": " ".join(ranking[:K])}

        for needed in NEEDED:
            row[f"{needed}_in_top5"] = "yes" if needed in ranking[:K] else "no"
            row[f"{needed}_rank"] = ranking.index(needed) + 1

        rows.append(row)

    write_csv("outputs/t1_baseline.csv", rows)

    ids = [c["id"] for c in chunks]

    print(
        f"Chunks: {len(chunks)}, ids run conduct-1 to conduct-{len(chunks)} with no gaps:",
        ids == [f"conduct-{i}" for i in range(1, len(chunks) + 1)],
    )

    print("conduct-2 :", chunks[1]["text"][:100])

    print("conduct-25:", chunks[24]["text"][:100])

    print(
        f"Over {MAX_TOKENS} tokens:",
        ", ".join(f"{s['id']} ({s['tokens']})" for s in long_sections),
    )

    for row in rows:
        print(
            f"{row['question']}  conduct-2 rank {row['conduct-2_rank']}, conduct-25 rank {row['conduct-25_rank']}"
        )


if __name__ == "__main__":
    main()
