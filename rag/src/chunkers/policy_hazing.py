import re

from chunkers import pdf_reader

PART = "University Policies and Guidelines for Students"
PAGES = (146, 153)
START = "Rules and Regulations Implementing"
NOTE = "NOTA BENE"

SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*", re.IGNORECASE)
CHAPTER_TITLE = re.compile(r"Rule ([IVX]+) - ")


def read_rules(handbook):
    title, pieces = [], []

    chapter = None
    title_style = None
    previous = None

    lines = pdf_reader.read_lines(handbook, *PAGES)

    for line in lines:
        if title_style is None:
            if line["text"].startswith(START):
                title, previous = [line["text"]], "title"
                title_style = (line["size"], line["bold"])

                pieces.append(
                    {
                        "id": "hazing-preamble",
                        "kind": "preamble",
                        "chapter": None,
                        "page": line["page"],
                        "lines": [],
                    }
                )
            continue

        if line["text"].startswith(NOTE):
            pieces.append(
                {
                    "id": "hazing-nota-bene",
                    "kind": "note",
                    "chapter": None,
                    "page": line["page"],
                    "lines": [line["text"]],
                }
            )
            break

        if previous == "title" and (line["size"], line["bold"]) == title_style:
            title.append(line["text"])
            continue

        label = SECTION_LABEL.match(line["text"])

        if line["bold"] and CHAPTER_TITLE.match(line["text"]):
            chapter = {"title": line["text"]}
            kind = "chapter"
        elif line["bold"] and previous == "chapter":
            chapter["title"] += " " + line["text"]
            kind = "chapter"
        elif label:
            pieces.append(
                {
                    "id": f"hazing-{label.group(1)}",
                    "kind": "section",
                    "chapter": chapter,
                    "page": line["page"],
                    "lines": [line["text"][label.end() :]],
                }
            )
            kind = "section"
        else:
            pieces[-1]["lines"].append(line["text"])
            kind = "body"

        previous = kind

    for line in lines:
        pieces[-1]["lines"].append(line["text"])

    return " ".join(title).rstrip("*"), pieces


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def heading_of(text):
    match = re.match(r"(.+?)(?:[.*–]|-\s)", text)

    if match and len(match.group(1).split()) <= 15:
        return match.group(1).strip()

    return ""


def heading_for(piece, text):
    if piece["kind"] == "section":
        return heading_of(text)

    if piece["kind"] == "note":
        return NOTE

    return ""


def chunk(handbook):
    title, pieces = read_rules(handbook)

    chunks = []

    for piece in pieces:
        text = clean(piece["lines"])

        chunks.append(
            {
                "id": piece["id"],
                "heading": heading_for(piece, text),
                "part": PART,
                "document": title,
                "chapter": piece["chapter"]["title"] if piece["chapter"] else "",
                "page": piece["page"],
                "text": text,
            }
        )

    return chunks, []
