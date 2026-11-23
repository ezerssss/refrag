import re

from chunkers import pdf_reader

PART = "University Policies and Guidelines for Students"
PAGES = (131, 145)
START = "Revised Rules and Regulations"

SECTION_LABEL = re.compile(r"SECTION (\d+)\.\s*", re.IGNORECASE)
CHAPTER_TITLE = re.compile(r"Rule ([IVX]+) - ")


def read_rules(handbook):
    title, pieces, footnotes = [], [], []

    chapter = None
    title_style = None
    previous = None

    for line in pdf_reader.read_lines(handbook, *PAGES):
        if title_style is None:
            if line["text"].startswith(START):
                title, previous = [line["text"]], "title"
                title_style = (line["size"], line["bold"])

                pieces.append(
                    {
                        "id": "fraternity-preamble",
                        "chapter": None,
                        "page": line["page"],
                        "lines": [],
                    }
                )
            continue

        if previous == "title" and (line["size"], line["bold"]) == title_style:
            title.append(line["text"])
            continue

        label = SECTION_LABEL.match(line["text"])
        chapter_title = CHAPTER_TITLE.match(line["text"])

        if line["size"] < 10:
            if previous == "footnote" and not line["text"].startswith("*"):
                footnotes[-1]["footnote"] += " " + line["text"]
            else:
                footnotes.append(
                    {"falls_in": pieces[-1]["id"], "footnote": line["text"]}
                )
            kind = "footnote"
        elif line["bold"] and chapter_title:
            chapter = {"roman": chapter_title.group(1), "title": line["text"]}

            pieces.append(
                {
                    "id": f"fraternity-{chapter['roman']}-preamble",
                    "chapter": chapter,
                    "page": line["page"],
                    "lines": [],
                }
            )
            kind = "chapter"
        elif line["bold"] and previous == "chapter":
            chapter["title"] += " " + line["text"]
            kind = "chapter"
        elif label:
            pieces.append(
                {
                    "id": f"fraternity-{chapter['roman']}-{label.group(1)}",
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

    return " ".join(title).rstrip("*"), pieces, footnotes


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def drop_footnote_marks(text):
    return re.sub(r"\s*\[?\*+—?\]?", "", text)


def chunk(handbook):
    title, pieces, footnotes = read_rules(handbook)

    chunks = [
        {
            "id": piece["id"],
            "heading": "",
            "part": PART,
            "document": title,
            "chapter": piece["chapter"]["title"] if piece["chapter"] else "",
            "page": piece["page"],
            "text": drop_footnote_marks(re.sub(r"^-\s*", "", clean(piece["lines"]))),
        }
        for piece in pieces
        if piece["lines"]
    ]

    return chunks, footnotes
