import re

from chunkers import pdf_reader

PART = "University Policies and Guidelines for Students"

CONDUCT = {
    "id": "conduct",
    "pages": (84, 95),
    "start": "Rules and Regulations on",
    "end": "Special Power as Regards",
}
ASH = {
    "id": "ash",
    "pages": (98, 118),
    "start": "UP Anti-Sexual Harassment Code",
    "end": None,
}

SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*", re.IGNORECASE)


def read_document(handbook, document):
    title, pieces, footnotes = [], [], []

    title_style = None
    previous = None

    for line in pdf_reader.read_lines(handbook, *document["pages"]):
        if title_style is None:
            if line["text"].startswith(document["start"]):
                title, previous = [line["text"]], "title"
                title_style = (line["size"], line["bold"])

                pieces.append(
                    {
                        "id": f"{document['id']}-preamble",
                        "kind": "preamble",
                        "page": line["page"],
                        "lines": [],
                    }
                )
            continue

        if document["end"] and line["text"].startswith(document["end"]):
            break

        if previous == "title" and (line["size"], line["bold"]) == title_style:
            title.append(line["text"])
            continue

        label = SECTION_LABEL.match(line["text"])

        if line["size"] < 10:
            if previous == "footnote" and not line["text"].startswith("*"):
                footnotes[-1]["footnote"] += " " + line["text"]
            else:
                footnotes.append(
                    {"falls_in": pieces[-1]["id"], "footnote": line["text"]}
                )
            kind = "footnote"
        elif label:
            pieces.append(
                {
                    "id": f"{document['id']}-{label.group(1)}",
                    "kind": "section",
                    "page": line["page"],
                    "lines": [line["text"][label.end() :]],
                }
            )
            kind = "section"
        else:
            pieces[-1]["lines"].append(line["text"])
            kind = "body"

        previous = kind

    return " ".join(title).rstrip("*"), pieces, footnotes


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def drop_footnote_marks(text):
    return re.sub(r"\s*\[?\*+—?\]?", "", text)


def heading_of(text):
    match = re.match(r"(.+?)(?:[.*–]|-\s)", text)

    if match and len(match.group(1).split()) <= 15:
        return match.group(1).strip()

    return ""


def chunk(handbook, document):
    title, pieces, footnotes = read_document(handbook, document)

    chunks = []

    for piece in pieces:
        if not piece["lines"]:
            continue

        text = clean(piece["lines"])
        heading = heading_of(text) if piece["kind"] == "section" else ""

        chunks.append(
            {
                "id": piece["id"],
                "heading": heading,
                "part": PART,
                "document": title,
                "chapter": "",
                "page": piece["page"],
                "text": drop_footnote_marks(text),
            }
        )

    return chunks, footnotes
