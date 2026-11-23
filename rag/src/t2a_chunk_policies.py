import csv
import json
import random
import re
from itertools import groupby

import pymupdf
from transformers import AutoTokenizer

PDF = "data/upv-student-handbook-for-ay-2024-2025.pdf"
MODEL = "BAAI/bge-small-en-v1.5"
MAX_TOKENS = 512
PAGE_OFFSET = 4
PART = "University Policies and Guidelines for Students"

DOCUMENTS = [
    {"id": "rights", "pages": (82, 83), "start": "Student Rights and Obligations"},
    {
        "id": "conduct",
        "pages": (84, 95),
        "start": "Rules and Regulations on",
        "end": "Special Power as Regards",
    },
    {
        "id": "special-power",
        "pages": (95, 96),
        "start": "Special Power as Regards",
        "end": "Immediate Reporting of",
    },
    {"id": "pending-cases", "pages": (96, 97), "start": "Immediate Reporting of"},
    {"id": "ash", "pages": (98, 118), "start": "UP Anti-Sexual Harassment Code"},
    {
        "id": "org-guidelines",
        "pages": (119, 126),
        "start": "UPV Guidelines for Student",
    },
    {
        "id": "soa-policies",
        "pages": (127, 129),
        "start": "Student Organizations and Activities (SOA)",
    },
    {
        "id": "soa-requirements",
        "pages": (130, 130),
        "start": "Student Organizations and Activities",
    },
    {
        "id": "fraternity",
        "pages": (131, 145),
        "start": "Revised Rules and Regulations",
        "no_headings": True,
    },
    {
        "id": "hazing",
        "pages": (146, 153),
        "start": "Rules and Regulations Implementing",
        "end": "NOTA BENE",
    },
    {"id": "privacy", "pages": (154, 171), "start": "UP Privacy Notice for Students"},
]

EXPECTED_SECTIONS = {"conduct": 28, "ash": 33, "fraternity": 34, "hazing": 17}

FOOTER = re.compile(
    r"STUDENT HANDBOOK \| \d+|\d+ \| UNIVERSITY OF THE PHILIPPINES VISAYAS|_+"
)
SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*", re.IGNORECASE)
CHAPTER_TITLE = re.compile(r"Rule ([IVX]+) - ")


def read_rows(handbook, first_page, last_page):
    for page in range(first_page, last_page + 1):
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

            spans = [s for line in row for s in line["spans"] if s["text"].strip()]

            if text and not FOOTER.fullmatch(text):
                yield text, max(s["size"] for s in spans), all(
                    s["flags"] & 16 for s in spans
                ), page - PAGE_OFFSET


def read_document(handbook, document):
    title, sections, footnotes = [], [], []
    unsectioned = [{"chapter": None, "lines": []}]

    current = unsectioned[0]["lines"]

    chapter = None
    title_style = None
    title_page = None
    previous = None

    for text, size, bold, page in read_rows(handbook, *document["pages"]):
        if title_style is None:
            if text.startswith(document["start"]):
                title, title_style, previous = [text], (size, bold), "title"
                title_page = page
            continue

        if document.get("end") and text.startswith(document["end"]):
            break

        if previous == "title" and (size, bold) == title_style:
            title.append(text)
            continue

        label = SECTION_LABEL.match(text)

        if size < 10:
            if previous == "footnote" and not text.startswith("*"):
                footnotes[-1]["text"] += " " + text
            else:
                footnotes.append(
                    {"section": sections[-1] if sections else None, "text": text}
                )
            kind = "footnote"
        elif bold and CHAPTER_TITLE.match(text):
            chapter = {"roman": CHAPTER_TITLE.match(text).group(1), "title": text}
            unsectioned.append({"chapter": chapter, "lines": []})
            current = unsectioned[-1]["lines"]
            kind = "chapter"
        elif bold and previous == "chapter":
            chapter["title"] += " " + text
            kind = "chapter"
        elif label:
            sections.append(
                {
                    "number": label.group(1),
                    "chapter": chapter,
                    "page": page,
                    "lines": [text[label.end() :]],
                }
            )
            current = sections[-1]["lines"]
            kind = "section"
        else:
            current.append(text)
            kind = "body"

        previous = kind

    return " ".join(title).rstrip("*"), title_page, sections, unsectioned, footnotes


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def heading_of(text):
    match = re.match(r"(.+?)(?:[.*–]|-\s)", text)

    if match and len(match.group(1).split()) <= 15:
        return match.group(1).strip()

    return ""


def chunk_document(handbook, document):
    title, title_page, sections, unsectioned, footnotes = read_document(
        handbook, document
    )

    if not sections:
        chunk = {
            "id": document["id"],
            "heading": title,
            "part": PART,
            "document": title,
            "chapter": "",
            "page": title_page,
            "text": clean(unsectioned[0]["lines"]),
        }

        return (
            [chunk],
            [{"falls_in": document["id"], "footnote": f["text"]} for f in footnotes],
            [],
        )

    numbers = [s["number"] for s in sections]
    repeats = len(set(numbers)) < len(numbers)

    chunks = []
    for section in sections:
        text = clean(section["lines"])
        chapter = section["chapter"]

        if repeats:
            section["id"] = f"{document['id']}-{chapter['roman']}-{section['number']}"
        else:
            section["id"] = f"{document['id']}-{section['number']}"

        chunks.append(
            {
                "id": section["id"],
                "heading": "" if document.get("no_headings") else heading_of(text),
                "part": PART,
                "document": title,
                "chapter": chapter["title"] if chapter else "",
                "page": section["page"],
                "text": re.sub(r"^-\s*", "", text),
            }
        )

    footnote_rows = [
        {
            "falls_in": (
                f["section"]["id"] if f["section"] else "(before the first section)"
            ),
            "footnote": f["text"],
        }
        for f in footnotes
    ]

    left_out = [
        {
            "document": document["id"],
            "chapter": piece["chapter"]["title"] if piece["chapter"] else "",
            "text": clean(piece["lines"]),
        }
        for piece in unsectioned
        if piece["lines"]
    ]

    return chunks, footnote_rows, left_out


def write_csv(path, rows, fields):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    handbook = pymupdf.open(PDF)
    tokenizer = AutoTokenizer.from_pretrained(MODEL)

    chunks, footnotes, left_out = [], [], []

    for document in DOCUMENTS:
        new_chunks, new_footnotes, new_left_out = chunk_document(handbook, document)

        chunks += new_chunks
        footnotes += new_footnotes
        left_out += new_left_out

    for chunk in chunks:
        chunk["tokens"] = len(tokenizer.encode(chunk["text"], verbose=False))

    long_sections = [
        {"id": c["id"], "heading": c["heading"], "tokens": c["tokens"]}
        for c in chunks
        if c["tokens"] > MAX_TOKENS
    ]

    with open("outputs/chunks_policies.json", "w") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    write_csv("outputs/t2a_footnotes.csv", footnotes, ["falls_in", "footnote"])
    write_csv("outputs/t2a_left_out.csv", left_out, ["document", "chapter", "text"])
    write_csv(
        "outputs/t2a_long_sections.csv", long_sections, ["id", "heading", "tokens"]
    )

    ids = [c["id"] for c in chunks]
    for doc_id, expected in EXPECTED_SECTIONS.items():
        found = sum(i.startswith(doc_id + "-") for i in ids)
        print(f"{doc_id:11} {found} sections, expected {expected}")

    print(f"Total chunks: {len(chunks)}")
    print("No empty chunks:", all(c["text"] for c in chunks))
    print("Ids are unique:", len(ids) == len(set(ids)))

    with open("outputs/chunks_conduct.json") as f:
        t1 = [(c["id"], c["heading"], c["text"]) for c in json.load(f)]

    print(
        "Conduct chunks same as T1:",
        t1
        == [
            (c["id"], c["heading"], c["text"])
            for c in chunks
            if c["id"].startswith("conduct-")
        ],
    )
    print(
        f"Over {MAX_TOKENS} tokens:",
        ", ".join(f"{s['id']} ({s['tokens']})" for s in long_sections),
    )
    print(
        f"Left out of every chunk: {len(left_out)} pieces, see outputs/t2a_left_out.csv"
    )
    print(
        "10 random chunks to check against the PDF:",
        " ".join(
            random.Random(197).sample(
                [i for i in ids if not i.startswith("conduct-")], 10
            )
        ),
    )


if __name__ == "__main__":
    main()
