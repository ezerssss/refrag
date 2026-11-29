import csv
import json

from build_graph import load_graph

ANSWER_KEY = "data/gold_references.csv"
OUTPUT = "outputs/references/missed_links.csv"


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
    with open("outputs/chunks.json") as f:
        chunk_ids = {c["id"] for c in json.load(f)}

    links = load_links(chunk_ids)
    outgoing, _ = load_graph()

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
