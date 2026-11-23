import re

from chunkers import pdf_reader

PART = "Support Services and Facilities"
PAGES = (48, 82)
END = "Student Rights and Obligations"
HEADING_SIZE = 12
OFFICE_SIZE = 14
SMALLEST_TEXT = 7


def read_lines(handbook):
    for page, row in pdf_reader.read_fragments(handbook, *PAGES):
        row = [[s for s in fragment if s["size"] >= SMALLEST_TEXT] for fragment in row]

        line = pdf_reader.make_line(page, row)

        if line:
            yield line


def is_heading(line):
    return line["bold"] and line["size"] >= HEADING_SIZE and line["text"].isupper()


def read_sections(handbook):
    sections = []

    previous = None

    lines = read_lines(handbook)

    for line in lines:
        if line["text"].startswith(PART):
            break

    for line in lines:
        if line["text"].startswith(END):
            break

        if is_heading(line) and previous == "heading":
            sections[-1]["heading"] += " " + line["text"]
            sections[-1]["lines"].append(line["text"])
            kind = "heading"
        elif is_heading(line):
            sections.append(
                {
                    "id": f"support-{len(sections) + 1}",
                    "heading": line["text"],
                    "starts_office": line["size"] >= OFFICE_SIZE,
                    "page": line["page"],
                    "lines": [line["text"]],
                }
            )
            kind = "heading"
        else:
            sections[-1]["lines"].append(line["text"])
            kind = "body"

        previous = kind

    return sections


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines).replace("●", "● ")).strip()


def chunk(handbook):
    chunks = []

    office = None

    for section in read_sections(handbook):
        if section["starts_office"]:
            office = section["heading"]

        chunks.append(
            {
                "id": section["id"],
                "heading": section["heading"],
                "part": PART,
                "document": office,
                "chapter": "",
                "page": section["page"],
                "text": clean(section["lines"]),
            }
        )

    return chunks, []
