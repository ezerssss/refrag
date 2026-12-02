import re

THRESHOLD = 90

EXAMPLE_LINK = ("conduct-25", "conduct-2")

NUMBERED_DOCUMENTS = {"conduct", "ash", "hazing"}

DOCUMENT_NAMES = {
    "Rules and Regulations on Student Conduct and Discipline": "conduct",
    "SDT Rules": "conduct",
    "Anti-Sexual Harassment Code": "ash",
    "Revised Rules and Regulations Governing Fraternities, Sororities and Other"
    " Student Organizations": "fraternity",
    "Rules and Regulations Implementing Republic Act No. 8049": "hazing",
}

SECTION_REFERENCE = re.compile(
    r"\b(?:Rule (?P<rule>[IVX]+),?\s+)?Sec(?:tion)?s?\.?\s*"
    r"(?P<numbers>\d+(?:\s*,?\s*\([a-zA-Z]\))?"
    r"(?:\s*(?:,|and|or)\s*\d+(?:\s*\([a-zA-Z]\))?)*)",
    re.IGNORECASE,
)
PRECEDING_REFERENCE = re.compile(r"\bthe preceding (?:section|rule)\b", re.IGNORECASE)
PAGE_REFERENCE = re.compile(r"\bpage (?P<page>\d+)\b", re.IGNORECASE)
OTHER_DOCUMENT = re.compile(r"\s*,?\s*of (?!these |this )", re.IGNORECASE)

TOPIC = (
    r"(?:the\s+)?(?P<topic>[^.,;:()]+?)"
    r"(?=\s+(?:and|or|who|which|that)\b|[.,;:()]|$)"
)

POINTERS = {
    "the rules on": re.compile(rf"\bthe rules on\s+{TOPIC}", re.IGNORECASE),
    "subject to": re.compile(rf"\bsubject to\s+{TOPIC}", re.IGNORECASE),
    "as provided in": re.compile(rf"\bas provided in\s+{TOPIC}", re.IGNORECASE),
}


def names_other_document(chunk, match):
    return OTHER_DOCUMENT.match(chunk["text"], match.end()) is not None


def named_document(chunk, match):
    other = OTHER_DOCUMENT.match(chunk["text"], match.end())

    if other is None:
        return chunk["id"].split("-")[0]

    name = chunk["text"][other.end() :].removeprefix("the ")

    for full_name, document in DOCUMENT_NAMES.items():
        if name.startswith(full_name):
            return document

    return None


def section_in_document(document, number):
    return f"{document}-{number}"


def section_in_chapter(source, rule, number):
    chapter = rule.upper() if rule else source.split("-")[1]

    return f"fraternity-{chapter}-{number}"


def section_targets(chunk, match):
    document = named_document(chunk, match)

    if document is None:
        return [], "names another document"

    numbers = re.findall(r"\d+", match["numbers"])

    if document == "fraternity":
        return [section_in_chapter(chunk["id"], match["rule"], n) for n in numbers], ""

    if document in NUMBERED_DOCUMENTS:
        return [section_in_document(document, n) for n in numbers], ""

    return [], "document has no numbered sections"


def preceding_targets(chunk, previous):
    if previous and previous["document"] == chunk["document"]:
        return [previous["id"]], ""

    return [], "no section before it"


def page_targets(chunk, match, chunks):
    if names_other_document(chunk, match):
        return [], "names another document"

    starts = [c["id"] for c in chunks if c["page"] == int(match["page"])]

    if len(starts) == 1:
        return starts, ""

    return [], f"{len(starts)} chunks start there"
