import csv
import json
import os
import sys
from itertools import combinations
from statistics import mean

from scipy.stats import wilcoxon

sys.path.append("../rag/src")

from build_graph import load_graph
from retrieve import reference_aware
from search import build_index, rank_sections

CHUNKS = "../rag/outputs/chunks.json"
EDGES = "../rag/outputs/references/edges.csv"
ANSWER_KEY = "data/gold_references.csv"
OUTPUT = "outputs/results"
MOST_SECTIONS = 5
DIRECTIONS = ["both", "outgoing", "incoming"]
GROUPS = [
    "all",
    "single-hop",
    "multi-hop",
    "link in the graph",
    "link not in the graph",
    "multi-hop with no link",
]


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def load_questions(path):
    with open(path, newline="") as f:
        return [{**row, "needed": row["needed"].split()} for row in csv.DictReader(f)]


def load_answer_key_links(chunk_ids):
    links = {}

    with open(ANSWER_KEY, newline="") as f:
        for row in csv.DictReader(f):
            if row["checked"] != "yes" or row["label"] not in ("explicit", "implicit"):
                continue

            if row["target"] not in chunk_ids:
                continue

            pair = frozenset((row["source"], row["target"]))
            links.setdefault(pair, set()).add(row["label"])

    return links


def graph_pairs(outgoing):
    return {frozenset((s, t)) for s, targets in outgoing.items() for t in targets}


def describe_link(question, links, in_graph):
    if question["group"] == "single-hop":
        return "", ""

    needed = question["needed"]
    pairs = {
        frozenset((a, b))
        for a in needed
        for b in needed
        if a != b and frozenset((a, b)) in links
    }

    if not pairs:
        return "no", ""

    return "yes", "yes" if pairs & in_graph else "no"


def groups_of(row):
    groups = ["all", row["group"]]

    if row["link"] == "no":
        groups.append("multi-hop with no link")

    if row["link"] == "yes":
        groups.append("multi-hop with a link")
        groups.append(
            "link in the graph" if row["in_graph"] == "yes" else "link not in the graph"
        )

    return groups


def prepare(path):
    with open(CHUNKS) as f:
        chunks = json.load(f)

    questions = load_questions(path)
    links = load_answer_key_links({c["id"] for c in chunks})
    outgoing, incoming = load_graph(EDGES)
    in_graph = graph_pairs(outgoing)

    for q in questions:
        q["link"], q["in_graph"] = describe_link(q, links, in_graph)

    index = build_index(chunks)
    rankings = {
        q["id"]: [chunk_id for chunk_id, _ in rank_sections(index, q["question"])]
        for q in questions
    }

    return questions, rankings, (outgoing, incoming)


def signed_rank_test(differences):
    nonzero = [d for d in differences if d != 0]
    test = {"differences": len(nonzero), "statistic": "", "p_value": "", "result": ""}

    if not differences:
        return {**test, "result": "no questions"}

    if not nonzero:
        return {**test, "result": "no difference"}

    statistic, p_value = wilcoxon(nonzero, method="exact")

    return {**test, "statistic": statistic, "p_value": round(p_value, 4)}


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


def plain_row(group, n, scored):
    for (_, k, m), per_question in scored.items():
        if k + m == n:
            chosen = [s for s in per_question if group in s["groups"]]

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


def direction_rows(scored, settings):
    rows = []

    for k, m in settings:
        for first, second in combinations(DIRECTIONS, 2):
            a = [s["system"][2] for s in scored[(first, k, m)]]
            b = [s["system"][2] for s in scored[(second, k, m)]]
            test = signed_rank_test([x - y for x, y in zip(a, b)])

            rows.append(
                {
                    "start": f"top {k}",
                    "limit": m,
                    "first": first,
                    "second": second,
                    "first_f1": round(mean(a), 3),
                    "second_f1": round(mean(b), 3),
                    "questions_differing": test["differences"],
                    "p_value": test["result"] or test["p_value"],
                }
            )

    return rows


def main():
    questions, rankings, graph = prepare(sys.argv[1])

    settings = [
        (k, m) for m in range(1, MOST_SECTIONS) for k in range(1, MOST_SECTIONS - m + 1)
    ]
    rows = []
    scored = {}

    for direction in DIRECTIONS:
        for k, m in settings:
            scored[(direction, k, m)] = [
                score_question(q, rankings[q["id"]], graph, k, m, direction)
                for q in questions
            ]

            rows += [
                summary_row(g, direction, k, m, scored[(direction, k, m)])
                for g in GROUPS
            ]

    allowed = []

    for group in GROUPS:
        for n in range(2, MOST_SECTIONS + 1):
            allowed.append(plain_row(group, n, scored))
            allowed += system_rows(group, n, rows)

    os.makedirs(OUTPUT, exist_ok=True)
    write_csv(f"{OUTPUT}/limits.csv", rows)
    write_csv(f"{OUTPUT}/sections_allowed.csv", allowed)
    write_csv(f"{OUTPUT}/directions.csv", direction_rows(scored, settings))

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
