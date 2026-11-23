import csv
import json
import random
import re
import statistics
from itertools import groupby

import pymupdf
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_huggingface import HuggingFaceEmbeddings
from transformers import AutoTokenizer

PDF = "data/upv-student-handbook-for-ay-2024-2025.pdf"
MODEL = "BAAI/bge-small-en-v1.5"
MAX_TOKENS = 512
PIECE_TOKENS = 510
OVERLAP = 50
PAGE_OFFSET = 4
K = 5
POLICIES = "University Policies and Guidelines for Students"

PARTS = [
    {
        "id": "academic",
        "name": "Academic Information",
        "pages": (20, 48),
        "end": "Support Services and Facilities",
        "heading_size": 11,
        "document_size": 11,
        "footnotes": True,
    },
    {
        "id": "support",
        "name": "Support Services and Facilities",
        "pages": (48, 82),
        "end": "Student Rights and Obligations",
        "heading_size": 12,
        "document_size": 14,
        "footnotes": False,
    },
]

QUESTIONS = [
    ("T1", "What is the penalty for cheating in an exam?"),
    ("T1", "What happens to a student caught gambling on campus?"),
    ("T1", "How long is the suspension for bringing a knife to the university?"),
    ("T1", "What is the punishment for drinking alcohol inside a dormitory?"),
    ("T1", "What penalty does a student get for damaging university property?"),
    ("new", "what happens if i got caught cheating during an exam?"),
    ("new", "i got caught gambling with my friends, are we in big trouble?"),
    ("new", "is it okay to bring a knife to school?"),
    (
        "new",
        "me and my friends were drinking beer in the university dorm, is that okay?",
    ),
    ("new", "whats the penalty for damaging university property"),
    ("new", "what will happen if I got caught with bringing shabu inside school?"),
    ("tried earlier", "What will happen if i bring shabu in the university?"),
]
NEEDED = ["conduct-2", "conduct-25"]

FOOTER = re.compile(
    r"STUDENT HANDBOOK \| \d+|\d+ \| UNIVERSITY OF THE PHILIPPINES VISAYAS|_+"
)


def read_rows(handbook, first_page, last_page):
    for page in range(first_page, last_page + 1):
        lines = [
            line
            for block in handbook[page].get_text("dict")["blocks"]
            for line in block.get("lines", [])
        ]

        for _, row in groupby(lines, key=lambda line: round(line["bbox"][3])):
            row_spans = [[s for s in line["spans"] if s["size"] >= 7] for line in row]

            text = " ".join(
                "".join(s["text"] for s in line).strip() for line in row_spans
            ).strip()

            spans = [s for line in row_spans for s in line if s["text"].strip()]

            if not text or FOOTER.fullmatch(text):
                continue

            lead = []
            for s in spans:
                if not s["flags"] & 16:
                    break
                lead.append(s["text"].strip())

            yield {
                "page": page - PAGE_OFFSET,
                "text": text,
                "size": max(s["size"] for s in spans),
                "bold": len(lead) == len(spans),
                "lead": " ".join(lead),
            }


def is_heading(row, part):
    return row["bold"] and row["size"] >= part["heading_size"] and row["text"].isupper()


def is_run_in_heading(row):
    return row["lead"].endswith(".") and not row["bold"]


def read_part(handbook, part):
    sections, footnotes, before_first = [], [], []

    previous = None

    rows = read_rows(handbook, *part["pages"])

    for row in rows:
        if row["text"].startswith(part["name"]):
            break

    for row in rows:
        if row["text"].startswith(part["end"]):
            break

        if part["footnotes"] and row["size"] < 10:
            if previous == "footnote" and not row["text"].startswith("*"):
                footnotes[-1]["footnote"] += " " + row["text"]
            else:
                footnotes.append({"section": sections[-1], "footnote": row["text"]})
            kind = "footnote"
        elif is_heading(row, part) and previous == "heading":
            sections[-1]["heading"] += " " + row["text"]
            sections[-1]["lines"].append(row["text"])
            kind = "heading"
        elif is_heading(row, part):
            sections.append(
                {
                    "heading": row["text"],
                    "starts_document": row["size"] >= part["document_size"],
                    "page": row["page"],
                    "lines": [row["text"]],
                }
            )
            kind = "heading"
        elif is_run_in_heading(row) and sections:
            sections.append(
                {
                    "heading": row["lead"].rstrip("."),
                    "starts_document": False,
                    "page": row["page"],
                    "lines": [row["text"]],
                }
            )
            kind = "run-in"
        elif sections:
            sections[-1]["lines"].append(row["text"])
            kind = "body"
        else:
            before_first.append(row["text"])
            kind = "body"

        previous = kind

    return sections, footnotes, before_first


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines).replace("●", "● ")).strip()


def chunk_part(handbook, part):
    sections, footnotes, before_first = read_part(handbook, part)

    chunks = []
    document = None

    for number, section in enumerate(sections, start=1):
        section["id"] = f"{part['id']}-{number}"

        if section["starts_document"]:
            document = section["heading"]

        chunks.append(
            {
                "id": section["id"],
                "heading": section["heading"],
                "part": part["name"],
                "document": document,
                "chapter": "",
                "page": section["page"],
                "text": clean(section["lines"]),
            }
        )

    footnote_rows = [
        {"falls_in": f["section"]["id"], "footnote": f["footnote"]} for f in footnotes
    ]

    return chunks, footnote_rows, before_first


def split_into_pieces(text, tokenizer):
    encoding = tokenizer(
        text, add_special_tokens=False, return_offsets_mapping=True, verbose=False
    )

    offsets = encoding["offset_mapping"]
    words = encoding.word_ids()

    if len(offsets) <= PIECE_TOKENS:
        return [text]

    pieces = []
    start = 0

    while True:
        end = start + PIECE_TOKENS

        if end >= len(offsets):
            pieces.append(text[offsets[start][0] :])
            return pieces

        while words[end] == words[end - 1]:
            end -= 1

        pieces.append(text[offsets[start][0] : offsets[end - 1][1]])

        start = end - OVERLAP
        while words[start] == words[start - 1]:
            start -= 1


def pieces_of(chunks, tokenizer):
    return [
        (chunk["id"], piece)
        for chunk in chunks
        for piece in split_into_pieces(chunk["text"], tokenizer)
    ]


def build_index(chunks):
    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    embeddings = HuggingFaceEmbeddings(
        model_name=MODEL, encode_kwargs={"normalize_embeddings": True}
    )

    pieces = pieces_of(chunks, tokenizer)

    return FAISS.from_texts(
        [piece for _, piece in pieces],
        embeddings,
        metadatas=[{"id": chunk_id} for chunk_id, _ in pieces],
        distance_strategy=DistanceStrategy.MAX_INNER_PRODUCT,
    )


def rank_sections(index, question):
    ranking = {}

    for doc, score in index.similarity_search_with_score(
        question, k=index.index.ntotal
    ):
        if doc.metadata["id"] not in ranking:
            ranking[doc.metadata["id"]] = score

    return list(ranking.items())


def join_pieces(pieces):
    text = pieces[0]

    for piece in pieces[1:]:
        start = next(i for i in range(len(text)) if piece.startswith(text[i:]))
        text += piece[len(text) - start :]

    return text


def run_baseline(index, index_name):
    rows = []

    for question_set, question in QUESTIONS:
        ranking = [chunk_id for chunk_id, _ in rank_sections(index, question)]

        row = {
            "index": index_name,
            "set": question_set,
            "question": question,
            "top5": " ".join(ranking[:K]),
        }

        for needed in NEEDED:
            row[f"{needed}_in_top5"] = "yes" if needed in ranking[:K] else "no"
            row[f"{needed}_rank"] = ranking.index(needed) + 1

        rows.append(row)

    return rows


def part_stats(chunks):
    rows = []

    for part in [p["name"] for p in PARTS] + [POLICIES]:
        tokens = [c["tokens"] for c in chunks if c["part"] == part]

        rows.append(
            {
                "part": part,
                "chunks": len(tokens),
                "min": min(tokens),
                "median": statistics.median(tokens),
                "max": max(tokens),
                "over_512": sum(t > MAX_TOKENS for t in tokens),
            }
        )

    return rows


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    handbook = pymupdf.open(PDF)
    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    chunks, footnotes = [], []

    for part in PARTS:
        new_chunks, new_footnotes, before_first = chunk_part(handbook, part)

        chunks += new_chunks
        footnotes += new_footnotes

        print(f"{part['name']}: {len(new_chunks)} chunks")
        print("  Text before the first heading:", before_first or "none")

    with open("outputs/chunks_policies.json") as f:
        chunks += json.load(f)

    for chunk in chunks:
        chunk["tokens"] = len(tokenizer.encode(chunk["text"], verbose=False))

    pieces = pieces_of(chunks, tokenizer)

    long_sections = [
        {
            "id": c["id"],
            "heading": c["heading"],
            "tokens": c["tokens"],
            "pieces": sum(chunk_id == c["id"] for chunk_id, _ in pieces),
        }
        for c in chunks
        if c["tokens"] > MAX_TOKENS
    ]

    with open("outputs/chunks.json", "w") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    write_csv("outputs/t2b_footnotes.csv", footnotes)
    write_csv("outputs/t2b_long_sections.csv", long_sections)
    write_csv("outputs/t2b_part_stats.csv", part_stats(chunks))

    conduct = [c for c in chunks if c["id"].startswith("conduct-")]

    rows = run_baseline(build_index(conduct), "28 conduct sections")
    rows += run_baseline(build_index(chunks), "whole handbook")

    write_csv("outputs/t2_baseline_full.csv", rows)

    ids = [c["id"] for c in chunks]

    print(f"Total chunks: {len(chunks)}")
    print("No empty chunks:", all(c["text"] for c in chunks))
    print("Ids are unique:", len(ids) == len(set(ids)))
    print("Every chunk has a page:", all(c.get("page") for c in chunks))

    print(
        "Every piece is at most 512 tokens:",
        all(
            len(tokenizer.encode(piece, verbose=False)) <= MAX_TOKENS
            for _, piece in pieces
        ),
    )

    print(
        "Pieces join back into the section text:",
        all(
            join_pieces([p for chunk_id, p in pieces if chunk_id == c["id"]])
            == c["text"]
            for c in chunks
        ),
    )

    print(f"Pieces in the index: {len(pieces)}")

    for s in long_sections:
        print(f"  {s['id']} ({s['tokens']} tokens): {s['pieces']} pieces")

    for row in part_stats(chunks):
        print(row)

    for row in rows:
        print(
            f"{row['index']:20} {row['set']:13}",
            f"conduct-2 rank {row['conduct-2_rank']:>3},",
            f"conduct-25 rank {row['conduct-25_rank']:>3}  {row['question']}",
        )

    print(
        "10 random chunks to check against the PDF:",
        " ".join(
            random.Random(197).sample(
                [c["id"] for c in chunks if c["part"] != POLICIES], 10
            )
        ),
    )


if __name__ == "__main__":
    main()
