import csv
import json
import os
from collections import Counter

from references import explicit, handbook, implicit

OUTPUT = "outputs/references"
EDGES = f"{OUTPUT}/edges.csv"
CHECKED = "data/edges_checked.csv"


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def merge_edges(hits):
    edges = {}

    for h in hits:
        key = (h["source"], h["target"], h["type"])

        if key in edges:
            edges[key]["mentions"] += 1
            continue

        edges[key] = {
            "source": h["source"],
            "target": h["target"],
            "type": h["type"],
            "matched": h["matched"],
            "mentions": 1,
            "context": h["context"],
        }

    return list(edges.values())


def section_degrees(chunks, edges):
    links = {(e["source"], e["target"]) for e in edges}

    outgoing = Counter(source for source, _ in links)
    incoming = Counter(target for _, target in links)

    return [
        {
            "id": c["id"],
            "heading": c["heading"],
            "outgoing": outgoing[c["id"]],
            "incoming": incoming[c["id"]],
        }
        for c in chunks
    ]


def load_graph(path=EDGES):
    outgoing, incoming = {}, {}

    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            outgoing.setdefault(row["source"], set()).add(row["target"])
            incoming.setdefault(row["target"], set()).add(row["source"])

    return outgoing, incoming


def print_precision(edges):
    with open(CHECKED, newline="") as f:
        checked = {
            (row["source"], row["target"], row["matched"]): row["correct"].lower()
            for row in csv.DictReader(f)
        }

    verdicts = [
        (e, checked.get((e["source"], e["target"], e["matched"]), "")) for e in edges
    ]

    for kind in ["explicit", "implicit", "all"]:
        rows = [v for e, v in verdicts if kind in ("all", e["type"])]
        done = [v for v in rows if v in ("yes", "no")]
        correct = done.count("yes")

        share = f"{correct / len(done):.1%}" if done else "-"

        print(
            f"Precision, {kind}: {correct} of {len(done)} checked edges correct"
            f" ({share}), {len(rows) - len(done)} not checked"
        )

    for e, v in verdicts:
        if v not in ("yes", "no"):
            print(f"  not checked: {e['source']} -> {e['target']} ({e['matched']})")


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    candidates = implicit.find_candidates(chunks)

    os.makedirs(OUTPUT, exist_ok=True)

    write_csv(f"{OUTPUT}/implicit_candidates.csv", candidates)

    print(f"Implicit candidates: {len(candidates)}")

    if handbook.THRESHOLD is None:
        print(
            "No threshold yet. Pick one from"
            f" {OUTPUT}/implicit_candidates.csv"
            " and set THRESHOLD in src/references/handbook.py."
        )
        return

    hits = explicit.find_references(chunks)
    hits += implicit.find_references(candidates, handbook.THRESHOLD)

    edges = merge_edges([h for h in hits if h["target"]])
    unlinked = [
        {k: h[k] for k in ["source", "matched", "reason", "context"]}
        for h in hits
        if not h["target"]
    ]
    degrees = section_degrees(chunks, edges)

    write_csv(EDGES, edges)
    write_csv(f"{OUTPUT}/unlinked_references.csv", unlinked)
    write_csv(f"{OUTPUT}/section_degrees.csv", degrees)

    types = Counter(e["type"] for e in edges)

    print(f"Threshold: {handbook.THRESHOLD}")
    print(
        f"Edges: {len(edges)} ({types['explicit']} explicit,"
        f" {types['implicit']} implicit)"
    )
    print(f"References with no edge: {len(unlinked)}")
    source, target = handbook.EXAMPLE_LINK

    print(
        f"Edge {source} -> {target}:",
        any(e["source"] == source and e["target"] == target for e in edges),
    )

    print("Most referenced sections:")

    for row in sorted(degrees, key=lambda r: -r["incoming"])[:5]:
        print(f"  {row['id']} {row['heading']}: {row['incoming']} incoming")

    if os.path.exists(CHECKED):
        print_precision(edges)
    else:
        print(f"No {CHECKED} yet, so no precision.")


if __name__ == "__main__":
    main()
