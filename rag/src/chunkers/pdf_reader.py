import re
from itertools import groupby

PAGE_OFFSET = 4

FOOTER = re.compile(
    r"STUDENT HANDBOOK \| \d+|\d+ \| UNIVERSITY OF THE PHILIPPINES VISAYAS|_+"
)


def read_fragments(handbook, first_page, last_page):
    for page in range(first_page, last_page + 1):
        fragments = [
            fragment
            for block in handbook[page].get_text("dict")["blocks"]
            for fragment in block.get("lines", [])
        ]

        for _, row in groupby(fragments, key=lambda f: round(f["bbox"][3])):
            yield page - PAGE_OFFSET, [spans_of(fragment) for fragment in row]


def spans_of(fragment):
    return [
        {"text": s["text"], "size": s["size"], "bold": bool(s["flags"] & 16)}
        for s in fragment["spans"]
    ]


def make_line(page, row):
    text = " ".join("".join(s["text"] for s in spans).strip() for spans in row).strip()

    if not text or FOOTER.fullmatch(text):
        return None

    spans = [s for fragment in row for s in fragment if s["text"].strip()]

    return {
        "page": page,
        "text": text,
        "size": max(s["size"] for s in spans),
        "bold": all(s["bold"] for s in spans),
        "spans": spans,
    }


def read_lines(handbook, first_page, last_page):
    for page, row in read_fragments(handbook, first_page, last_page):
        line = make_line(page, row)

        if line:
            yield line
