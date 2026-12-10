import os
import sys
from statistics import mean

from evaluate import OUTPUT, groups_of, prepare, signed_rank_test, write_csv

sys.path.append("../rag/src")

from retrieve import reference_aware

STARTS = [1, 2, 3, 4, 5]
LIMITS = [1, 2, 3, 4, 5]
DIRECTIONS = ["both", "outgoing", "incoming"]
GROUPS = [
    "all",
    "single-hop",
    "multi-hop",
    "link in the graph",
    "link not in the graph",
    "multi-hop with no link",
]


def measures(needed, returned):
    found = len(needed & set(returned))
    recall = found / len(needed)
    precision = found / len(returned)

    if found == 0:
        return recall, precision, 0

    return recall, precision, 2 * precision * recall / (precision + recall)


def score_question(q, ranking, graph, k, m, direction):
    outgoing, incoming = graph
    needed = set(q["needed"])
    system = reference_aware(ranking, outgoing, incoming, k, m, direction)

    return {
        "groups": groups_of(q),
        "system": measures(needed, system),
        "plain": measures(needed, ranking[: k + m]),
        "sections": len(system),
    }


def summary_row(group, direction, k, m, scored):
    chosen = [s for s in scored if group in s["groups"]]
    test = signed_rank_test([s["system"][2] - s["plain"][2] for s in chosen])

    return {
        "group": group,
        "questions": len(chosen),
        "direction": direction,
        "limit": m,
        "start": f"top {k}",
        "compared_with": f"top {k + m}",
        "system_recall": round(mean(s["system"][0] for s in chosen), 3),
        "system_precision": round(mean(s["system"][1] for s in chosen), 3),
        "system_f1": round(mean(s["system"][2] for s in chosen), 3),
        "plain_recall": round(mean(s["plain"][0] for s in chosen), 3),
        "plain_precision": round(mean(s["plain"][1] for s in chosen), 3),
        "plain_f1": round(mean(s["plain"][2] for s in chosen), 3),
        "system_sections": round(mean(s["sections"] for s in chosen), 2),
        "questions_differing": test["differences"],
        "p_value": test["result"] or test["p_value"],
    }


def plain_row(group, n, scored_by_setting):
    for (k, m), scored in scored_by_setting.items():
        if k + m == n:
            chosen = [s for s in scored if group in s["groups"]]

            return {
                "group": group,
                "sections_allowed": n,
                "search": f"top {n} (plain)",
                "recall": round(mean(s["plain"][0] for s in chosen), 3),
                "precision": round(mean(s["plain"][1] for s in chosen), 3),
                "f1": round(mean(s["plain"][2] for s in chosen), 3),
                "sections_returned": n,
                "p_value": "",
            }


def system_rows(group, n, rows):
    chosen = [
        r
        for r in rows
        if r["group"] == group
        and r["direction"] == "both"
        and r["limit"] + int(r["start"].split()[1]) == n
    ]

    return [
        {
            "group": group,
            "sections_allowed": n,
            "search": f"{r['start']} + {r['limit']} link{'s' if r['limit'] > 1 else ''}",
            "recall": r["system_recall"],
            "precision": r["system_precision"],
            "f1": r["system_f1"],
            "sections_returned": r["system_sections"],
            "p_value": r["p_value"],
        }
        for r in sorted(chosen, key=lambda r: r["start"], reverse=True)
    ]


def main():
    questions, rankings, graph, _, _ = prepare(sys.argv[1])

    rows = []
    scored_by_setting = {}

    for direction in DIRECTIONS:
        for m in LIMITS:
            for k in STARTS:
                scored = [
                    score_question(q, rankings[q["id"]], graph, k, m, direction)
                    for q in questions
                ]

                rows += [summary_row(g, direction, k, m, scored) for g in GROUPS]

                if direction == "both":
                    scored_by_setting[(k, m)] = scored

    allowed = []

    for group in GROUPS:
        for n in range(2, 11):
            allowed.append(plain_row(group, n, scored_by_setting))
            allowed += system_rows(group, n, rows)

    os.makedirs(OUTPUT, exist_ok=True)
    write_csv(f"{OUTPUT}/limits.csv", rows)
    write_csv(f"{OUTPUT}/sections_allowed.csv", allowed)

    for row in rows:
        if row["group"] == "all" and row["direction"] == "both":
            print(
                f"limit {row['limit']}, {row['start']} vs {row['compared_with']}:"
                f" system {row['system_recall']} {row['system_precision']}"
                f" {row['system_f1']}, plain {row['plain_recall']}"
                f" {row['plain_precision']} {row['plain_f1']},"
                f" sections {row['system_sections']}, p {row['p_value']}"
            )


if __name__ == "__main__":
    main()
