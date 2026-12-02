from references import handbook


def context_of(text, match):
    return text[max(0, match.start() - 100) : match.end() + 100]


def hit(chunk, match, target, reason, kind):
    return {
        "source": chunk["id"],
        "target": target,
        "type": kind,
        "matched": match.group(0),
        "context": context_of(chunk["text"], match),
        "reason": reason,
    }


def links(chunk, match, targets, reason, ids, kind="explicit"):
    if not targets:
        return [hit(chunk, match, "", reason, kind)]

    return [
        (
            hit(chunk, match, target, "", kind)
            if target in ids
            else hit(chunk, match, "", f"no section {target}", kind)
        )
        for target in targets
    ]


def section_references(chunk, ids):
    hits = []

    for match in handbook.SECTION_REFERENCE.finditer(chunk["text"]):
        targets, reason = handbook.section_targets(chunk, match)
        hits += links(chunk, match, targets, reason, ids)

    return hits


def preceding_references(chunk, previous, ids):
    hits = []

    for match in handbook.PRECEDING_REFERENCE.finditer(chunk["text"]):
        targets, reason = handbook.preceding_targets(chunk, previous)
        hits += links(chunk, match, targets, reason, ids, "implicit")

    return hits


def page_references(chunk, chunks, ids):
    hits = []

    for match in handbook.PAGE_REFERENCE.finditer(chunk["text"]):
        targets, reason = handbook.page_targets(chunk, match, chunks)
        hits += links(chunk, match, targets, reason, ids)

    return hits


def find_references(chunks):
    ids = {chunk["id"] for chunk in chunks}

    hits = []

    for i, chunk in enumerate(chunks):
        previous = chunks[i - 1] if i > 0 else None

        hits += section_references(chunk, ids)
        hits += preceding_references(chunk, previous, ids)
        hits += page_references(chunk, chunks, ids)

    return hits
