"""T1: chunk the conduct rules, embed them, and run a top-5 baseline on 5 penalty questions.

Run from inside rag/:  .venv/bin/python src/t1_conduct_baseline.py
"""
import csv
import json
import re

import pymupdf
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import AutoTokenizer

PDF = "data/upv-student-handbook-for-ay-2024-2025.pdf"
MODEL = "BAAI/bge-small-en-v1.5"
# PDF index = printed page + 4. The conduct rules are printed pages 80 to 91.
FIRST_PAGE, LAST_PAGE = 84, 95
END_MARKER = "Special Power as Regards Student Discipline"  # the text right after Section 28
MAX_TOKENS = 512  # bge-small cuts off anything longer
K = 5

QUESTIONS = [
    "What is the penalty for cheating in an exam?",
    "What happens to a student caught gambling on campus?",
    "How long is the suspension for bringing a knife to the university?",
    "What is the punishment for drinking alcohol inside a dormitory?",
    "What penalty does a student get for damaging university property?",
]
NEEDED = ["conduct-2", "conduct-25"]

FOOTER = re.compile(r"^(STUDENT HANDBOOK \| \d+|\d+ \| UNIVERSITY OF THE PHILIPPINES VISAYAS)$")
UNDERSCORES = re.compile(r"^_+$")
# Uppercase only, so in-text references like "Section 2 (a)" are not split points.
SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*")


def read_lines():
    """Yield (text, is_footnote) for every line of the conduct pages, in reading order.

    Footnotes are found by font size (body is 11 pt, footnotes 8 or 9 pt), not by
    position, because on page 85 the first line of Section 5 is printed below the footnotes.
    """
    doc = pymupdf.open(PDF)
    for page_index in range(FIRST_PAGE, LAST_PAGE + 1):
        for block in doc[page_index].get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                text = "".join(span["text"] for span in line["spans"]).strip()
                if not text or FOOTER.match(text) or UNDERSCORES.match(text):
                    continue
                is_footnote = max(span["size"] for span in line["spans"]) < 10
                yield text, is_footnote


def split_body_and_footnotes():
    """Return the body text as one string, and the footnotes with the body offset where each one appeared."""
    body_lines, footnotes = [], []
    started = False
    offset = 0
    for text, is_footnote in read_lines():
        if not started:
            started = text.startswith("SECTION 1.")  # skip the title above Section 1
            if not started:
                continue
        if text.startswith(END_MARKER):
            break
        if is_footnote:
            # A footnote starts with *, **, *** or *—. Other small lines continue the previous one.
            if text.startswith("*") or not footnotes:
                footnotes.append({"offset": offset, "text": text})
            else:
                footnotes[-1]["text"] += " " + text
        else:
            body_lines.append(text)
            offset += len(text) + 1
    # Justified lines often come out one word per line, so lines are joined with spaces.
    return " ".join(body_lines), footnotes


def heading_of(text):
    """The heading is the text up to the first period or asterisk, if it is short.

    Section 3 and Section 28 have no separate heading in the handbook, so they get "".
    """
    match = re.match(r"([^.*]+)[.*]", text)
    if match and len(match.group(1).split()) <= 10:
        return match.group(1).strip()
    return ""


def make_chunks(body, tokenizer):
    labels = list(SECTION_LABEL.finditer(body))
    chunks = []
    for i, label in enumerate(labels):
        end = labels[i + 1].start() if i + 1 < len(labels) else len(body)
        text = re.sub(r"\s+", " ", body[label.end():end]).strip()
        chunks.append({
            "id": f"conduct-{label.group(1)}",
            "heading": heading_of(text),
            "text": text,
            "tokens": len(tokenizer.encode(text, verbose=False)),  # includes the [CLS] and [SEP] tokens
            "start": label.start(),
        })
    return chunks


def chunk_at(chunks, offset):
    """The chunk whose text was being read at this body offset.

    Strict "<": a section that starts right after the footnote has not begun yet.
    """
    current = chunks[0]["id"]
    for chunk in chunks:
        if chunk["start"] < offset:
            current = chunk["id"]
    return current


def build_index(chunks):
    # Normalized vectors + inner product = cosine similarity, so a higher score is better.
    embeddings = HuggingFaceEmbeddings(model_name=MODEL, encode_kwargs={"normalize_embeddings": True})
    return FAISS.from_texts(
        [c["text"] for c in chunks],
        embeddings,
        metadatas=[{"id": c["id"]} for c in chunks],
        distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT,
    )


def rank_all(index, question, n):
    """All section ids, most similar first."""
    return [doc.metadata["id"] for doc, _ in index.similarity_search_with_score(question, k=n)]


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    tokenizer = AutoTokenizer.from_pretrained(MODEL)
    body, footnotes = split_body_and_footnotes()
    chunks = make_chunks(body, tokenizer)

    with open("outputs/chunks_conduct.json", "w") as f:
        json.dump([{k: c[k] for k in ("id", "heading", "text", "tokens")} for c in chunks], f, indent=2)

    write_csv("outputs/t1_footnotes.csv",
              [{"falls_in": chunk_at(chunks, fn["offset"]), "footnote": fn["text"]} for fn in footnotes])

    long_sections = [{"id": c["id"], "heading": c["heading"], "tokens": c["tokens"]}
                     for c in chunks if c["tokens"] > MAX_TOKENS]
    write_csv("outputs/t1_long_sections.csv", long_sections or [{"id": "", "heading": "", "tokens": ""}])

    index = build_index(chunks)
    rows = []
    for question in QUESTIONS:
        ranking = rank_all(index, question, len(chunks))
        row = {"question": question, "top5": " ".join(ranking[:K])}
        for needed in NEEDED:
            row[f"{needed}_in_top5"] = "yes" if needed in ranking[:K] else "no"
            row[f"{needed}_rank"] = ranking.index(needed) + 1
        rows.append(row)
    write_csv("outputs/t1_baseline.csv", rows)

    # Checks for the "Done when" of T1.
    print(f"Chunks: {len(chunks)}, first {chunks[0]['id']}, last {chunks[-1]['id']}")
    print("Ids run 1..N with no gaps:", [c["id"] for c in chunks] == [f"conduct-{i}" for i in range(1, len(chunks) + 1)])
    for c in chunks:
        print(f"  {c['id']:11} {c['tokens']:4} tokens  {c['heading'] or '(no heading)'}")
    print("\nconduct-2 :", chunks[1]["text"][:80])
    print("conduct-25:", chunks[24]["text"][:80])
    print(f"\nSections over {MAX_TOKENS} tokens:", long_sections or "none")
    print("\nFootnotes and the chunk they fall in:")
    for fn in footnotes:
        print(f"  {chunk_at(chunks, fn['offset'])}: {fn['text'][:90]}")
    print("\nBaseline (top-5):")
    for row in rows:
        print(f"  {row['question']}\n    top5: {row['top5']}"
              f"\n    conduct-2 rank {row['conduct-2_rank']}, conduct-25 rank {row['conduct-25_rank']}")


if __name__ == "__main__":
    main()
