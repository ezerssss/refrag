import csv
import json

from baseline import QUESTIONS
from build_graph import load_graph
from search import build_index, rank_sections

K = 5
M = 3
OUTPUT = "outputs/retrieval.csv"


def baseline(ranking):
    return ranking[:K]


def quantity_control(ranking):
    return ranking[: K + M]


def neighbours_of(sections, outgoing, incoming):
    return {
        linked
        for section in sections
        for linked in outgoing.get(section, set()) | incoming.get(section, set())
    }


def reference_aware(ranking, outgoing, incoming):
    top = ranking[:K]
    linked = neighbours_of(top, outgoing, incoming)

    added = [s for s in ranking if s in linked and s not in top][:M]
    fill = [s for s in ranking if s not in top and s not in added][: M - len(added)]

    return top + added + fill, len(added)


def retrieve(index, question, outgoing, incoming):
    ranking = [chunk_id for chunk_id, _ in rank_sections(index, question)]

    with_references, from_links = reference_aware(ranking, outgoing, incoming)

    return {
        "question": question,
        "baseline": " ".join(baseline(ranking)),
        "reference_aware": " ".join(with_references),
        "quantity_control": " ".join(quantity_control(ranking)),
        "from_links": from_links,
        "from_fill": len(with_references) - K - from_links,
    }


def print_checks(rows):
    results = [
        (
            row["baseline"].split(),
            row["reference_aware"].split(),
            row["quantity_control"].split(),
        )
        for row in rows
    ]

    print(
        "Reference-aware and quantity control return the same number of sections:",
        all(len(b) == len(c) == K + M for _, b, c in results),
    )

    print(
        f"Reference-aware starts with the same {K} as the baseline:",
        all(b[:K] == a for a, b, _ in results),
    )

    print(
        "No section comes twice in reference-aware:",
        all(len(set(b)) == len(b) for _, b, _ in results),
    )


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    index = build_index(chunks)
    outgoing, incoming = load_graph()

    rows = [retrieve(index, q, outgoing, incoming) for q in QUESTIONS]

    with open(OUTPUT, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        added = row["reference_aware"].split()[K:]

        print(row["question"])
        print(f"  baseline: {row['baseline']}")
        print(f"  added: {' '.join(added)}")
        print(f"  from links {row['from_links']}, from fill {row['from_fill']}")
        print()

    print_checks(rows)


if __name__ == "__main__":
    main()
