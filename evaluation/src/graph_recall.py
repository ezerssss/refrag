import csv
import json
import sys

sys.path.append("../rag/src")

from build_graph import load_graph

CHUNKS = "../rag/outputs/chunks.json"
EDGES = "../rag/outputs/references/edges.csv"
CHECKED = "data/edges_checked.csv"
ANSWER_KEY = "data/gold_references.csv"
OUTPUT = "outputs/missed_links.csv"


def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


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


def load_links(chunk_ids):
    links = {}

    with open(ANSWER_KEY, newline="") as f:
        for row in csv.DictReader(f):
            if row["checked"] != "yes" or row["label"] not in ("explicit", "implicit"):
                continue

            kind = row["label"] if row["target"] in chunk_ids else "whole document"
            links.setdefault((row["source"], row["target"], kind), []).append(row)

    return links


def missed_link(source, target, kind, rows):
    return {
        "source": source,
        "target": target,
        "label": kind,
        "rows": " ".join(r["row"] for r in rows),
        "quote": rows[0]["quote"],
    }


def main():
    with open(CHUNKS) as f:
        chunk_ids = {c["id"] for c in json.load(f)}

    print_precision(read_csv(EDGES))
    print()

    links = load_links(chunk_ids)
    outgoing, _ = load_graph(EDGES)

    missed = []

    for kind in ["explicit", "implicit"]:
        of_kind = [(s, t, rows) for (s, t, k), rows in links.items() if k == kind]
        found = [(s, t) for s, t, _ in of_kind if t in outgoing.get(s, set())]

        print(f"{kind.capitalize()} links in the graph: {len(found)} of {len(of_kind)}")

        missed += [
            missed_link(s, t, kind, rows)
            for s, t, rows in of_kind
            if (s, t) not in found
        ]

    whole = [key for key in links if key[2] == "whole document"]

    print(f"References to a whole document, not followed: {len(whole)}")

    with open(OUTPUT, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["source", "target", "label", "rows", "quote"]
        )
        writer.writeheader()
        writer.writerows(missed)

    print(f"Missed links: {len(missed)}, written to {OUTPUT}")


if __name__ == "__main__":
    main()
