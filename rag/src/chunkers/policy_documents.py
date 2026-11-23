import re

from chunkers import pdf_reader

PART = "University Policies and Guidelines for Students"

RIGHTS = {
    "id": "rights",
    "pages": (82, 83),
    "start": "Student Rights and Obligations",
    "end": None,
}
SPECIAL_POWER = {
    "id": "special-power",
    "pages": (95, 96),
    "start": "Special Power as Regards",
    "end": "Immediate Reporting of",
}
PENDING_CASES = {
    "id": "pending-cases",
    "pages": (96, 97),
    "start": "Immediate Reporting of",
    "end": None,
}
ORG_GUIDELINES = {
    "id": "org-guidelines",
    "pages": (119, 126),
    "start": "UPV Guidelines for Student",
    "end": None,
}
SOA_POLICIES = {
    "id": "soa-policies",
    "pages": (127, 129),
    "start": "Student Organizations and Activities (SOA)",
    "end": None,
}
SOA_REQUIREMENTS = {
    "id": "soa-requirements",
    "pages": (130, 130),
    "start": "Student Organizations and Activities",
    "end": None,
}
PRIVACY = {
    "id": "privacy",
    "pages": (154, 171),
    "start": "UP Privacy Notice for Students",
    "end": None,
}


def read_document(handbook, document):
    title, lines, footnotes = [], [], []

    title_style = None
    title_page = None
    previous = None

    for line in pdf_reader.read_lines(handbook, *document["pages"]):
        if title_style is None:
            if line["text"].startswith(document["start"]):
                title, previous = [line["text"]], "title"
                title_style = (line["size"], line["bold"])
                title_page = line["page"]
            continue

        if document["end"] and line["text"].startswith(document["end"]):
            break

        if previous == "title" and (line["size"], line["bold"]) == title_style:
            title.append(line["text"])
            continue

        if line["size"] < 10 and previous != "title":
            if previous == "footnote" and not line["text"].startswith("*"):
                footnotes[-1]["footnote"] += " " + line["text"]
            else:
                footnotes.append({"falls_in": document["id"], "footnote": line["text"]})
            kind = "footnote"
        else:
            lines.append(line["text"])
            kind = "body"

        previous = kind

    return " ".join(title).rstrip("*"), title_page, lines, footnotes


def clean(lines):
    return re.sub(r"\s+", " ", " ".join(lines)).strip()


def drop_footnote_marks(text):
    return re.sub(r"\s*\[?\*+—?\]?", "", text)


def chunk(handbook, document):
    title, page, lines, footnotes = read_document(handbook, document)

    chunks = [
        {
            "id": document["id"],
            "heading": title,
            "part": PART,
            "document": title,
            "chapter": "",
            "page": page,
            "text": f"{title} {drop_footnote_marks(clean(lines))}",
        }
    ]

    return chunks, footnotes
