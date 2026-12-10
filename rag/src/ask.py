import json

import anthropic

from build_graph import load_graph
from retrieve import reference_aware
from search import build_index, rank_sections

MODEL = "claude-opus-5-5"
K = 2
M = 3
QUESTION = "me and my friends were drinking in the university dorm, what happens if we get caught?"
PROMPT = "Answer the student's question using only these sections of the UPV Student Handbook. If the answer is not in them, say so."


def api_key():
    with open(".env") as f:
        for line in f:
            name, _, value = line.strip().partition("=")

            if name == "ANTHROPIC_API_KEY":
                return value


def answer(client, QUESTION, sections, by_id):
    context = "\n\n".join(f"{s}\n{by_id[s]['text']}" for s in sections)

    reply = client.messages.create(
        model=MODEL,
        max_tokens=8000,
        system=PROMPT,
        messages=[{"role": "user", "content": f"{context}\n\nQuestion: {question}"}],
    )

    return reply.content[-1].text


def main():
    with open("outputs/chunks.json") as f:
        chunks = json.load(f)

    by_id = {c["id"]: c for c in chunks}
    ranking = [s for s, _ in rank_sections(build_index(chunks), QUESTION)]
    outgoing, incoming = load_graph()

    baseline = ranking[: K + M]
    system = reference_aware(ranking, outgoing, incoming, k=K, m=M)

    client = anthropic.Anthropic(api_key=api_key())

    print(f"Question: {QUESTION}")

    print(f"\n=== Baseline: top {K + M} ===")
    print("Sections:", ", ".join(baseline), "\n")
    print(answer(client, QUESTION, baseline, by_id))

    print(f"\n=== Reference-aware: top {K} + {M} links ===")
    print("Sections:", ", ".join(system[:K]))
    print("From links:", ", ".join(system[K:]), "\n")
    print(answer(client, QUESTION, system, by_id))


if __name__ == "__main__":
    main()
