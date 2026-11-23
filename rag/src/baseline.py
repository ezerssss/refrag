import csv
import json

from search import build_index, rank_sections

K = 5

QUESTIONS = [
    "What is the penalty for cheating in an exam?",
    "What happens to a student caught gambling on campus?",
    "How long is the suspension for bringing a knife to the university?",
    "What is the punishment for drinking alcohol inside a dormitory?",
    "What penalty does a student get for damaging university property?",
    "what happens if i got caught cheating during an exam?",
    "i got caught gambling with my friends, are we in big trouble?",
    "is it okay to bring a knife to school?",
    "me and my friends were drinking beer in the university dorm, is that okay?",
    "whats the penalty for damaging university property",
    "what will happen if I got caught with bringing shabu inside school?",
    "What will happen if i bring shabu in the university?",
]
NEEDED = ["conduct-2", "conduct-25"]


def run_baseline(index):
    rows = []

    for question in QUESTIONS:
        ranking = [chunk_id for chunk_id, _ in rank_sections(index, question)]

        row = {"question": question, "top5": " ".join(ranking[:K])}

        for needed in NEEDED:
            row[f"{needed}_in_top5"] = "yes" if needed in ranking[:K] else "no"
            row[f"{needed}_rank"] = ranking.index(needed) + 1

        rows.append(row)

    return rows


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    rows = run_baseline(build_index(chunks))

    with open("outputs/baseline.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    for row in rows:
        print(row["question"])
        print(
            f"  conduct-2 rank {row['conduct-2_rank']},",
            f"conduct-25 rank {row['conduct-25_rank']}",
        )
        print(f"  top {K}: {row['top5']}")
        print()


if __name__ == "__main__":
    main()
