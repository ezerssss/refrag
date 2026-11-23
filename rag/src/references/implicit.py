import re

from rapidfuzz import fuzz

TOPIC = (
    r"(?:the\s+)?(?P<topic>[^.,;:()]+?)"
    r"(?=\s+(?:and|or|who|which|that)\b|[.,;:()]|$)"
)

POINTERS = {
    "the rules on": re.compile(rf"\bthe rules on\s+{TOPIC}", re.IGNORECASE),
    "subject to": re.compile(rf"\bsubject to\s+{TOPIC}", re.IGNORECASE),
    "as provided in": re.compile(rf"\bas provided in\s+{TOPIC}", re.IGNORECASE),
}


def context_of(text, match):
    return text[max(0, match.start() - 100) : match.end() + 100]


def best_heading(topic, source, chunks):
    scores = [
        (fuzz.ratio(topic.lower(), chunk["heading"].lower()), chunk)
        for chunk in chunks
        if chunk["heading"] and chunk["id"] != source
    ]

    return max(scores, key=lambda pair: pair[0])


def find_candidates(chunks):
    candidates = []

    for chunk in chunks:
        for pointer, pattern in POINTERS.items():
            for match in pattern.finditer(chunk["text"]):
                score, best = best_heading(match["topic"], chunk["id"], chunks)

                candidates.append(
                    {
                        "source": chunk["id"],
                        "pointer": pointer,
                        "matched": match.group(0),
                        "topic": match["topic"],
                        "best_target": best["id"],
                        "best_heading": best["heading"],
                        "score": round(score, 1),
                        "context": context_of(chunk["text"], match),
                    }
                )

    return sorted(candidates, key=lambda c: -c["score"])


def find_references(candidates, threshold):
    return [
        {
            "source": c["source"],
            "target": c["best_target"],
            "type": "implicit",
            "matched": c["matched"],
            "context": c["context"],
            "reason": "",
        }
        for c in candidates
        if c["score"] >= threshold
    ]
