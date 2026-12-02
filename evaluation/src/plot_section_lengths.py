import json
import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

CHUNKS = "../rag/outputs/chunks.json"
OUTPUT = "outputs/figures"
PARTS = [
    ("Academic Information", "Academic\nInformation"),
    ("Support Services and Facilities", "Support Services\nand Facilities"),
    (
        "University Policies and Guidelines for Students",
        "University Policies\nand Guidelines",
    ),
]
MODEL_LIMIT = 512
SPREAD = 0.28
TICKS = [20, 50, 100, 200, 512, 1000, 2000, 5000]


def load_lengths():
    with open(CHUNKS) as f:
        chunks = json.load(f)

    return {
        part: sorted(chunk["tokens"] for chunk in chunks if chunk["part"] == part)
        for part, _ in PARTS
    }


def heights(count, row):
    steps = [(i * 7) % 11 / 10 for i in range(count)]

    return [row + (step - 0.5) * 2 * SPREAD for step in steps]


def main():
    lengths = load_lengths()
    os.makedirs(OUTPUT, exist_ok=True)

    fig, ax = plt.subplots(figsize=(8, 3.2))

    for row, (part, _) in enumerate(PARTS):
        tokens = lengths[part]

        ax.scatter(
            tokens,
            heights(len(tokens), row),
            s=16,
            facecolors="white",
            edgecolors="black",
            linewidths=0.7,
        )

    ax.axvline(MODEL_LIMIT, color="black", linestyle="--", linewidth=0.9)

    ax.set_xscale("log")
    ax.set_xticks(TICKS)
    ax.set_xticklabels([f"{tick:,}" for tick in TICKS])
    ax.minorticks_off()
    ax.set_xlabel("Length of the section in tokens")
    ax.set_yticks(range(len(PARTS)))
    ax.set_yticklabels(
        [f"{label}\n(n = {len(lengths[part])})" for part, label in PARTS]
    )
    ax.set_ylim(len(PARTS) - 0.4, -0.6)
    ax.spines[["top", "right"]].set_visible(False)

    fig.tight_layout()

    fig.savefig(
        f"{OUTPUT}/section_lengths.pdf",
        bbox_inches="tight",
        metadata={"CreationDate": None},
    )
    fig.savefig(f"{OUTPUT}/section_lengths.png", dpi=200, bbox_inches="tight")

    plt.close(fig)

    print(f"wrote {OUTPUT}/section_lengths.pdf and {OUTPUT}/section_lengths.png")


if __name__ == "__main__":
    main()
