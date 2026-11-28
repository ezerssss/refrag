import re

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


def context_of(text, match):
    return text[max(0, match.start() - 100) : match.end() + 100]


def hit(chunk, match, target, reason):
    return {
        "source": chunk["id"],
        "target": target,
        "type": "explicit",
        "matched": match.group(0),
        "context": context_of(chunk["text"], match),
        "reason": reason,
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


def section_targets(source, document, match):
    numbers = re.findall(r"\d+", match["numbers"])

    if document == "fraternity":
        return [section_in_chapter(source, match["rule"], n) for n in numbers]

    if document in NUMBERED_DOCUMENTS:
        return [section_in_document(document, n) for n in numbers]

    return []


def section_references(chunk, ids):
    hits = []

    for match in SECTION_REFERENCE.finditer(chunk["text"]):
        document = named_document(chunk, match)

        if document is None:
            hits.append(hit(chunk, match, "", "names another document"))
            continue

        targets = section_targets(chunk["id"], document, match)

        if not targets:
            hits.append(hit(chunk, match, "", "document has no numbered sections"))
        else:
            for target in targets:
                if target in ids:
                    hits.append(hit(chunk, match, target, ""))
                else:
                    hits.append(hit(chunk, match, "", f"no section {target}"))

    return hits


def preceding_references(chunk, previous):
    hits = []

    for match in PRECEDING_REFERENCE.finditer(chunk["text"]):
        if previous and previous["document"] == chunk["document"]:
            link = hit(chunk, match, previous["id"], "")
            link["type"] = "implicit"
            hits.append(link)
        else:
            hits.append(hit(chunk, match, "", "no section before it"))

    return hits


def page_references(chunk, chunks):
    hits = []

    for match in PAGE_REFERENCE.finditer(chunk["text"]):
        starts = [c["id"] for c in chunks if c["page"] == int(match["page"])]

        if names_other_document(chunk, match):
            hits.append(hit(chunk, match, "", "names another document"))
        elif len(starts) == 1:
            hits.append(hit(chunk, match, starts[0], ""))
        else:
            hits.append(hit(chunk, match, "", f"{len(starts)} chunks start there"))

    return hits


def find_references(chunks):
    ids = {chunk["id"] for chunk in chunks}

    hits = []

    for i, chunk in enumerate(chunks):
        previous = chunks[i - 1] if i > 0 else None

        hits += section_references(chunk, ids)
        hits += preceding_references(chunk, previous)
        hits += page_references(chunk, chunks)

    return hits
