import csv
import json
import statistics

import pymupdf
from transformers import AutoTokenizer

from chunkers import (
    academic,
    policy_documents,
    policy_fraternity,
    policy_hazing,
    policy_sections,
    support,
)

PDF = "data/upv-student-handbook-for-ay-2024-2025.pdf"
CORRECTIONS = "data/chunk_corrections.csv"
MODEL = "BAAI/bge-small-en-v1.5"
MAX_TOKENS = 512


def chunk_handbook(handbook):
    steps = [
        academic.chunk(handbook),
        support.chunk(handbook),
        policy_documents.chunk(handbook, policy_documents.RIGHTS),
        policy_sections.chunk(handbook, policy_sections.CONDUCT),
        policy_documents.chunk(handbook, policy_documents.SPECIAL_POWER),
        policy_documents.chunk(handbook, policy_documents.PENDING_CASES),
        policy_sections.chunk(handbook, policy_sections.ASH),
        policy_documents.chunk(handbook, policy_documents.ORG_GUIDELINES),
        policy_documents.chunk(handbook, policy_documents.SOA_POLICIES),
        policy_documents.chunk(handbook, policy_documents.SOA_REQUIREMENTS),
        policy_fraternity.chunk(handbook),
        policy_hazing.chunk(handbook),
        policy_documents.chunk(handbook, policy_documents.PRIVACY),
    ]

    chunks = [chunk for new_chunks, _ in steps for chunk in new_chunks]
    footnotes = [footnote for _, new_footnotes in steps for footnote in new_footnotes]

    return chunks, footnotes


def apply_corrections(chunks):
    by_id = {chunk["id"]: chunk for chunk in chunks}

    with open(CORRECTIONS, newline="") as f:
        corrections = list(csv.DictReader(f))

    for row in corrections:
        if row["id"] not in by_id:
            raise SystemExit(f"Correction for {row['id']}: no chunk has this id")

        if row["field"] not in ("text", "heading"):
            raise SystemExit(
                f"Correction for {row['id']}: field must be text or heading"
            )

        value = by_id[row["id"]][row["field"]]
        found = value.count(row["find"])

        if found != 1:
            raise SystemExit(
                f"Correction for {row['id']}: the find text is in the {row['field']}"
                f" {found} times, not once"
            )

        by_id[row["id"]][row["field"]] = value.replace(row["find"], row["replace"])

    return len(corrections)


def part_stats(chunks):
    rows = []

    for part in dict.fromkeys(chunk["part"] for chunk in chunks):
        tokens = [chunk["tokens"] for chunk in chunks if chunk["part"] == part]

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

    chunks, footnotes = chunk_handbook(handbook)

    corrections = apply_corrections(chunks)

    for chunk in chunks:
        chunk["tokens"] = len(tokenizer.encode(chunk["text"], verbose=False))

    long_sections = [
        {"id": c["id"], "heading": c["heading"], "tokens": c["tokens"]}
        for c in chunks
        if c["tokens"] > MAX_TOKENS
    ]

    with open("outputs/chunks.json", "w") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    write_csv("outputs/footnotes.csv", footnotes)
    write_csv("outputs/long_sections.csv", long_sections)
    write_csv("outputs/part_stats.csv", part_stats(chunks))

    ids = [c["id"] for c in chunks]

    print(f"Chunks: {len(chunks)}")
    print("No empty chunks:", all(c["text"] for c in chunks))
    print("Ids are unique:", len(ids) == len(set(ids)))
    print("Every chunk has a page:", all(c["page"] for c in chunks))
    print(f"Corrections applied: {corrections}")
    print(f"Footnotes removed: {len(footnotes)}")
    print(f"Over {MAX_TOKENS} tokens: {len(long_sections)}")

    for row in part_stats(chunks):
        print(row)


if __name__ == "__main__":
    main()
