import csv
import os

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

SUMMARY = "outputs/results/summary.csv"
OUTPUT = "outputs/figures"
GROUPS = [
    ("all", "All"),
    ("single-hop", "Single-hop"),
    ("multi-hop", "Multi-hop"),
    ("multi-hop with a link", "Multi-hop\nwith a link"),
    ("link in the graph", "Link in\nthe graph"),
    ("multi-hop with no link", "Multi-hop\nwith no link"),
]
WAYS = [
    ("baseline", "Baseline (top 5)", "white", ""),
    ("reference_aware", "Reference-aware (top 5 + linked)", "0.55", "//"),
    ("quantity_control", "Quantity control (top 8)", "0.2", ""),
]
METRICS = [
    ("recall", "Recall"),
    ("full_hit_rate", "Full-Hit Rate"),
]
BAR_WIDTH = 0.26


def load_summary():
    with open(SUMMARY, newline="") as f:
        return {(row["group"], row["way"]): row for row in csv.DictReader(f)}


def group_label(summary, group, label):
    questions = summary[(group, "baseline")]["questions"]
    return f"{label}\n(n = {questions})"


def plot_metric(summary, metric, axis_label):
    fig, ax = plt.subplots(figsize=(8, 3.6))

    for i, (way, label, color, hatch) in enumerate(WAYS):
        values = [float(summary[(group, way)][metric]) for group, _ in GROUPS]
        positions = [g + (i - 1) * BAR_WIDTH for g in range(len(GROUPS))]

        bars = ax.bar(
            positions,
            values,
            BAR_WIDTH,
            label=label,
            color=color,
            hatch=hatch,
            edgecolor="black",
            linewidth=0.8,
        )
        ax.bar_label(bars, fmt="%.2f", fontsize=7, padding=2)

    ax.set_xticks(range(len(GROUPS)))
    ax.set_xticklabels([group_label(summary, g, label) for g, label in GROUPS])
    ax.set_ylabel(axis_label)
    ax.set_ylim(0, 1.12)
    ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=3, frameon=False)

    fig.tight_layout()

    fig.savefig(
        f"{OUTPUT}/{metric}.pdf", bbox_inches="tight", metadata={"CreationDate": None}
    )
    fig.savefig(f"{OUTPUT}/{metric}.png", dpi=200, bbox_inches="tight")

    plt.close(fig)


def main():
    summary = load_summary()
    os.makedirs(OUTPUT, exist_ok=True)

    for metric, axis_label in METRICS:
        plot_metric(summary, metric, axis_label)
        print(f"wrote {OUTPUT}/{metric}.pdf and {OUTPUT}/{metric}.png")


if __name__ == "__main__":
    main()
