import os
import sys

from evaluate import OUTPUT, evaluate, prepare, summarize, write_csv

SETTINGS = [(k, m, "both") for k in [3, 5, 10] for m in [1, 3, 5]] + [
    (5, 3, "outgoing"),
    (5, 3, "incoming"),
]


def main():
    questions, rankings, graph, tokens, _ = prepare(sys.argv[1])

    rows = []

    for k, m, direction in SETTINGS:
        scored = evaluate(questions, rankings, graph, tokens, k, m, direction)

        for row in summarize(scored, ["all"]):
            rows.append({"k": k, "m": m, "direction": direction, **row})

    os.makedirs(OUTPUT, exist_ok=True)
    write_csv(f"{OUTPUT}/settings.csv", rows)

    for row in rows:
        print(
            f"k {row['k']} m {row['m']} {row['direction']} {row['way']}:"
            f" recall {row['recall']}, full hit {row['full_hit_rate']},"
            f" sections {row['sections']}, tokens {row['tokens']}"
        )


if __name__ == "__main__":
    main()
