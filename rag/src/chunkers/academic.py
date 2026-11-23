import re
from itertools import takewhile

from chunkers import pdf_reader

PART = "Academic Information"
PAGES = (20, 48)
END = "Support Services and Facilities"
HEADING_SIZE = 11
SMALLEST_TEXT = 7


def read_lines(handbook):
    for page, row in pdf_reader.read_fragments(handbook, *PAGES):
        row = [[s for s in fragment if s["size"] >= SMALLEST_TEXT] for fragment in row]

        line = pdf_reader.make_line(page, row)

        if line:
            bold_start = takewhile(lambda s: s["bold"], line["spans"])
            line["lead"] = " ".join(s["text"].strip() for s in bold_start)
            yield line


def is_heading(line):
    return line["bold"] and line["size"] >= HEADING_SIZE and line["text"].isupper()


def is_run_in_heading(line):
    return line["lead"].endswith(".") and not line["bold"]


def read_sections(handbook):
    sections, footnotes = [], []

    previous = None

    lines = read_lines(handbook)

    for line in lines:
        if line["text"].startswith(PART):
            break

    for line in lines:
        if line["text"].startswith(END):
            break

        if line["size"] < 10:
            if previous == "footnote" and not line["text"].startswith("*"):
                footnotes[-1]["footnote"] += " " + line["text"]
            else:
                footnotes.append(
                    {"falls_in": sections[-1]["id"], "footnote": line["text"]}
                )
            kind = "footnote"
        elif is_heading(line) and previous == "heading":
            sections[-1]["heading"] += " " + line["text"]
            sections[-1]["document"] = sections[-1]["heading"]
            sections[-1]["lines"].append(line["text"])
            kind = "heading"
        elif is_heading(line):
            sections.append(
                {
                    "id": f"academic-{len(sections) + 1}",
                    "heading": line["text"],
                    "document": line["text"],
                    "page": line["page"],
                    "lines": [line["text"]],
                }
            )
            kind = "heading"
        elif is_run_in_heading(line):
            sections.append(
                {
                    "id": f"academic-{len(sections) + 1}",
                    "heading": line["lead"].rstrip("."),
                    "document": sections[-1]["document"],
                    "page": line["page"],
                    "lines": [line["text"]],
                }
            )
            kind = "run-in"
        else:
            sections[-1]["lines"].append(line["text"])
            kind = "body"

        previous = kind

    return sections, footnotes


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines).replace("●", "● ")).strip()


def chunk(handbook):
    sections, footnotes = read_sections(handbook)

    chunks = [
        {
            "id": section["id"],
            "heading": section["heading"],
            "part": PART,
            "document": section["document"],
            "chapter": "",
            "page": section["page"],
            "text": clean(section["lines"]),
        }
        for section in sections
    ]

    return chunks, footnotes
