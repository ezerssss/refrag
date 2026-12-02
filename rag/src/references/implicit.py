from rapidfuzz import fuzz

from references import handbook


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
        for pointer, pattern in handbook.POINTERS.items():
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
