K = 5
M = 3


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
