import csv
import json
import os
import sys
from statistics import mean

from scipy.stats import wilcoxon

sys.path.append("../rag/src")

from build_graph import load_graph
from retrieve import K, M, reference_aware
from search import build_index, rank_sections

CHUNKS = "../rag/outputs/chunks.json"
EDGES = "../rag/outputs/references/edges.csv"
ANSWER_KEY = "data/gold_references.csv"
OUTPUT = "outputs/results"
WAYS = ["baseline", "reference_aware", "quantity_control"]
GROUPS = [
    "all",
    "single-hop",
    "multi-hop",
    "multi-hop with a link",
    "multi-hop with no link",
    "link in the graph",
    "link not in the graph",
]
MISSED_FIELDS = [
    "id",
    "question",
    "section",
    "kind",
    "in_graph",
    "reference_aware",
    "quantity_control",
]
COMPARISONS = [
    ("baseline", "reference_aware"),
    ("reference_aware", "quantity_control"),
]


def baseline(ranking, k=K):
    return ranking[:k]


def quantity_control(ranking, k=K, m=M):
    return ranking[: k + m]


def write_csv(path, rows, fields=None):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields or list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def yes_no(value):
    return "yes" if value else "no"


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

    return "yes", yes_no(pairs & in_graph)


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

    tokens = {c["id"]: c["tokens"] for c in chunks}

    return questions, rankings, (outgoing, incoming), tokens, links


def score(question, way, returned, k, tokens):
    needed = question["needed"]
    found = [s for s in needed if s in returned]

    return {
        "id": question["id"],
        "group": question["group"],
        "link": question["link"],
        "in_graph": question["in_graph"],
        "way": way,
        "needed": " ".join(needed),
        "returned": " ".join(returned),
        "recall": len(found) / len(needed),
        "full_hit": int(len(found) == len(needed)),
        "sections": len(returned),
        "from_links": len(returned) - k if way == "reference_aware" else 0,
        "tokens": sum(tokens[s] for s in returned),
    }


def evaluate(questions, rankings, graph, tokens, k=K, m=M, direction="both"):
    outgoing, incoming = graph
    rows = []

    for q in questions:
        ranking = rankings[q["id"]]

        results = {
            "baseline": baseline(ranking, k),
            "reference_aware": reference_aware(
                ranking, outgoing, incoming, k, m, direction
            ),
            "quantity_control": quantity_control(ranking, k, m),
        }

        rows += [score(q, way, found, k, tokens) for way, found in results.items()]

    return rows


def average(rows, field):
    return round(mean(r[field] for r in rows), 3) if rows else ""


def summarize(rows, groups=GROUPS):
    summary = []

    for group in groups:
        for way in WAYS:
            chosen = [r for r in rows if r["way"] == way and group in groups_of(r)]

            summary.append(
                {
                    "group": group,
                    "way": way,
                    "questions": len(chosen),
                    "recall": average(chosen, "recall"),
                    "full_hit_rate": average(chosen, "full_hit"),
                    "sections": average(chosen, "sections"),
                    "tokens": average(chosen, "tokens"),
                    "from_links": average(chosen, "from_links"),
                }
            )

    return summary


def signed_rank_test(differences):
    nonzero = [d for d in differences if d != 0]
    test = {"differences": len(nonzero), "statistic": "", "p_value": "", "result": ""}

    if not differences:
        return {**test, "result": "no questions"}

    if not nonzero:
        return {**test, "result": "no difference"}

    statistic, p_value = wilcoxon(nonzero, method="exact")

    return {**test, "statistic": statistic, "p_value": round(p_value, 4)}


def run_tests(rows):
    recall = {(r["id"], r["way"]): r["recall"] for r in rows}
    tests = []

    for group in GROUPS:
        ids = [
            r["id"] for r in rows if r["way"] == "baseline" and group in groups_of(r)
        ]

        for first, second in COMPARISONS:
            differences = [recall[(i, second)] - recall[(i, first)] for i in ids]

            tests.append(
                {
                    "group": group,
                    "comparison": f"{first} vs {second}",
                    "questions": len(ids),
                    **signed_rank_test(differences),
                }
            )

    return tests


def link_kind(section, top, links, in_graph):
    joined = [frozenset((section, s)) for s in top if frozenset((section, s)) in links]

    for kind in ["explicit", "implicit"]:
        of_kind = [p for p in joined if kind in links[p]]

        if of_kind:
            return kind, yes_no(set(of_kind) & in_graph)

    return "none", ""


def missed_sections(questions, rows, links, in_graph):
    returned = {(r["id"], r["way"]): r["returned"].split() for r in rows}
    missed = []

    for q in questions:
        top = returned[(q["id"], "baseline")]

        for section in q["needed"]:
            if section in top:
                continue

            kind, link_in_graph = link_kind(section, top, links, in_graph)

            missed.append(
                {
                    "id": q["id"],
                    "question": q["question"],
                    "section": section,
                    "kind": kind,
                    "in_graph": link_in_graph,
                    "reference_aware": yes_no(
                        section in returned[(q["id"], "reference_aware")]
                    ),
                    "quantity_control": yes_no(
                        section in returned[(q["id"], "quantity_control")]
                    ),
                }
            )

    return missed


def count_missed(missed):
    counts = []

    for kind in ["explicit", "implicit", "none", "all"]:
        chosen = [r for r in missed if kind in ("all", r["kind"])]

        counts.append(
            {
                "kind": kind,
                "missed": len(chosen),
                "link_in_graph": sum(r["in_graph"] == "yes" for r in chosen),
                "reference_aware": sum(r["reference_aware"] == "yes" for r in chosen),
                "quantity_control": sum(r["quantity_control"] == "yes" for r in chosen),
            }
        )

    return counts


def print_table(rows):
    for row in rows:
        print("  ".join(f"{value}" for value in row.values()))


def main():
    questions, rankings, graph, tokens, links = prepare(sys.argv[1])
    in_graph = graph_pairs(graph[0])

    rows = evaluate(questions, rankings, graph, tokens)
    summary = summarize(rows)
    tests = run_tests(rows)
    missed = missed_sections(questions, rows, links, in_graph)
    counts = count_missed(missed)

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(f"{OUTPUT}/per_question.csv", rows)
    write_csv(f"{OUTPUT}/summary.csv", summary)
    write_csv(f"{OUTPUT}/tests.csv", tests)
    write_csv(f"{OUTPUT}/missed_sections.csv", missed, MISSED_FIELDS)
    write_csv(f"{OUTPUT}/missed_counts.csv", counts)

    print(f"Questions: {len(questions)}, k {K}, m {M}")
    print()
    print_table([r for r in summary if r["questions"]])
    print()
    print_table(tests)
    print()
    print_table(counts)


if __name__ == "__main__":
    main()
