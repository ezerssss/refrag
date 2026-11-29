import csv
import json

from baseline import QUESTIONS
from build_graph import load_graph
from search import build_index, rank_sections

K = 5
M = 3
OUTPUT = "outputs/retrieval.csv"


def baseline(ranking, k=K):
    return ranking[:k]


def quantity_control(ranking, k=K, m=M):
    return ranking[: k + m]


def neighbours_of(sections, outgoing, incoming, direction="both"):
    graphs = {
        "both": [outgoing, incoming],
        "outgoing": [outgoing],
        "incoming": [incoming],
    }[direction]

    return {
        linked
        for graph in graphs
        for section in sections
        for linked in graph.get(section, set())
    }


def reference_aware(ranking, outgoing, incoming, k=K, m=M, direction="both"):
    top = ranking[:k]
    linked = neighbours_of(top, outgoing, incoming, direction)

    added = [s for s in ranking if s in linked and s not in top][:m]

    return top + added


def retrieve(index, question, outgoing, incoming):
    ranking = [chunk_id for chunk_id, _ in rank_sections(index, question)]

    with_references = reference_aware(ranking, outgoing, incoming)

    return {
        "question": question,
        "baseline": " ".join(baseline(ranking)),
        "reference_aware": " ".join(with_references),
        "quantity_control": " ".join(quantity_control(ranking)),
        "from_links": len(with_references) - K,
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
        f"Reference-aware returns {K} to {K + M} sections:",
        all(K <= len(b) <= K + M for _, b, _ in results),
    )

    print(
        f"Quantity control returns {K + M} sections:",
        all(len(c) == K + M for _, _, c in results),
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
        print(f"  added from links ({row['from_links']}): {' '.join(added)}")
        print()

    print_checks(rows)


if __name__ == "__main__":
    main()
