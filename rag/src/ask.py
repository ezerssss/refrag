import json
import sys

from build_graph import load_graph
from retrieve import reference_aware
from search import build_index, rank_sections

K = 2
M = 3
QUESTION = "me and my friends were drinking in the university dorm, what happens if we get caught?"


def title(chunk):
    return " / ".join(part for part in [chunk["chapter"], chunk["heading"]] if part)


def print_sections(name, sections, ranking, by_id, added=()):
    print(f"\n{name}\n")
    print(f"  {'rank':<6}{'section':<19}title")

    for s in sections:
        mark = "  <- added by a link" if s in added else ""
        print(f"  {ranking.index(s) + 1:<6}{s:<19}{title(by_id[s])}{mark}")


def main():
    question = " ".join(sys.argv[1:]) or QUESTION

    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}

    vector_store = build_index(chunks)
    ranking = [section for section, _ in rank_sections(vector_store, question)]
    outgoing, incoming = load_graph()

    baseline = ranking[: K + M]
    with_links = reference_aware(ranking, outgoing, incoming, k=K, m=M)

    print(f"\nQuestion: {question}")

    print_sections(
        f"Baseline: the top {K + M} sections by similarity", baseline, ranking, by_id
    )

    print_sections(
        f"Reference-aware: the top {K}, plus up to {M} sections linked to them",
        with_links,
        ranking,
        by_id,
        added=with_links[K:],
    )


if __name__ == "__main__":
    main()
