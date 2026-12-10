import os
import sys
from statistics import mean

from evaluate import OUTPUT, prepare, signed_rank_test, write_csv

sys.path.append("../rag/src")

from retrieve import reference_aware

STARTS = [1, 2, 3, 4, 5]
LIMITS = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), ("no limit", None)]


def measures(needed, returned):
    found = len(needed & set(returned))
    recall = found / len(needed)
    precision = found / len(returned)

    if found == 0:
        return recall, precision, 0

    return recall, precision, 2 * precision * recall / (precision + recall)


def compare(questions, rankings, graph, k, m):
    outgoing, incoming = graph
    linked, same_size, sections = [], [], []

    for q in questions:
        needed = set(q["needed"])
        ranking = rankings[q["id"]]
        with_links = reference_aware(ranking, outgoing, incoming, k, m)

        linked.append(measures(needed, with_links))
        same_size.append(measures(needed, ranking[: len(with_links)]))
        sections.append(len(with_links))

    return linked, same_size, sections


def row_for(label, k, linked, same_size, sections):
    f1_differences = [a[2] - b[2] for a, b in zip(linked, same_size)]
    test = signed_rank_test(f1_differences)

    return {
        "limit": label,
        "start": f"top {k}",
        "reference_recall": round(mean(r for r, _, _ in linked), 3),
        "reference_precision": round(mean(p for _, p, _ in linked), 3),
        "reference_f1": round(mean(f for _, _, f in linked), 3),
        "semantic_recall": round(mean(r for r, _, _ in same_size), 3),
        "semantic_precision": round(mean(p for _, p, _ in same_size), 3),
        "semantic_f1": round(mean(f for _, _, f in same_size), 3),
        "sections": round(mean(sections), 2),
        "questions_differing": test["differences"],
        "p_value": test["p_value"] or test["result"],
    }


def main():
    questions, rankings, graph, _, _ = prepare(sys.argv[1])

    rows = []

    for label, m in LIMITS:
        for k in STARTS:
            linked, same_size, sections = compare(questions, rankings, graph, k, m)
            rows.append(row_for(label, k, linked, same_size, sections))

    os.makedirs(OUTPUT, exist_ok=True)
    write_csv(f"{OUTPUT}/same_size.csv", rows)

    for row in rows:
        print(
            f"limit {row['limit']}, {row['start']}:"
            f" reference {row['reference_recall']} {row['reference_precision']}"
            f" {row['reference_f1']}, semantic {row['semantic_recall']}"
            f" {row['semantic_precision']} {row['semantic_f1']},"
            f" sections {row['sections']}, differing {row['questions_differing']},"
            f" p {row['p_value']}"
        )


if __name__ == "__main__":
    main()
