"""Draw the README figures from the published result files.

Reads "Data Files" and writes PNG images to "docs/figures".

Run from any folder with:
    python "Python Code/02_figures.py"
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Data Files"
FIGURES = ROOT / "docs" / "figures"

BLUE, ORANGE = "#257de0", "#f47230"
GREY, INK, MUTED = "#b8b8b8", "#191919", "#666666"


def style_axes(ax):
    """Remove heavy borders and keep a light grid behind the data."""
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#d0d0d0")
    ax.grid(color="#ececec", linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(colors=MUTED, length=0)


def plot_change(count=6):
    """Compare 2011 and 2021 for the areas with the largest and smallest falls."""
    change = pd.read_excel(DATA / "bayesian_change.xlsx").sort_values("change_pp")
    shown = pd.concat([change.head(count), change.tail(count)]).iloc[::-1]
    gap = 1  # space between the two groups
    rows = [i + (gap if i >= count else 0) for i in range(len(shown))]

    fig, ax = plt.subplots(figsize=(8, 5.6))
    style_axes(ax)
    ax.grid(axis="y", visible=False)
    ax.hlines(rows, shown["posterior_mean_2021"], shown["posterior_mean_2011"],
              color=GREY, linewidth=2)
    ax.scatter(shown["posterior_mean_2011"], rows, s=60, color=ORANGE, label="2011", zorder=3)
    ax.scatter(shown["posterior_mean_2021"], rows, s=60, color=BLUE, label="2021", zorder=3)
    for row, change_pp, right in zip(rows, shown["change_pp"], shown["posterior_mean_2011"]):
        ax.annotate(f"{change_pp:+.1f}".replace("-", "−"), (right, row), xytext=(9, 0),
                    textcoords="offset points", va="center", color=MUTED, fontsize=9)
    ax.set_yticks(rows, shown["LA"], color=INK)
    ax.set_xlabel("Households deprived in at least one dimension (%)", color=MUTED)
    ax.set_xlim(right=ax.get_xlim()[1] + 2)
    ax.set_title("Largest and smallest falls in deprivation, 2011 to 2021",
                 loc="left", color=INK, fontsize=13, pad=26)
    ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1.0), ncols=2, frameon=False)
    fig.savefig(FIGURES / "deprivation_change.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


def plot_predictions():
    """Plot actual against predicted 2021 rates and label the nine outliers."""
    results = pd.read_excel(DATA / "ML Predictions.xlsx")
    above = results[results["dep_score_2021"] > results["bayes_ci_hi"]]
    below = results[results["dep_score_2021"] < results["bayes_ci_lo"]]
    inside = results.drop(above.index.union(below.index))

    fig, ax = plt.subplots(figsize=(8, 6))
    style_axes(ax)
    limits = [36, 68]
    ax.plot(limits, limits, color=MUTED, linewidth=1, linestyle="--")
    groups = [(inside, GREY, "Within the 95% interval"),
              (below, BLUE, "Less deprived than predicted"),
              (above, ORANGE, "More deprived than predicted")]
    for group, colour, label in groups:
        ax.scatter(group["bayes_predicted"], group["dep_score_2021"], s=46, color=colour,
                   edgecolor="white", linewidth=0.8, label=f"{label} ({len(group)})", zorder=3)

    for row in below.itertuples():
        # Salford sits next to Tower Hamlets, so its label goes further down.
        offset = (-2, -14) if row.LA == "Salford" else (7, -4)
        ax.annotate(row.LA, (row.bayes_predicted, row.dep_score_2021), xytext=offset,
                    textcoords="offset points", va="top", fontsize=8.5, color=INK)
    for row in above.itertuples():
        ax.annotate(row.LA, (row.bayes_predicted, row.dep_score_2021), xytext=(-7, 5),
                    textcoords="offset points", ha="right", fontsize=8.5, color=INK)
    ax.set(xlim=limits, ylim=limits)
    ax.set_xlabel("Predicted 2021 deprivation rate (%)", color=MUTED)
    ax.set_ylabel("Actual 2021 deprivation rate (%)", color=MUTED)
    ax.set_title("Nine authorities differ from what 2011 conditions predict",
                 loc="left", color=INK, fontsize=13, pad=12)
    ax.legend(loc="upper left", frameon=False)
    fig.savefig(FIGURES / "actual_vs_predicted.png", dpi=150, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    FIGURES.mkdir(parents=True, exist_ok=True)
    plot_change()
    plot_predictions()
    print(f"Figures saved to {FIGURES.relative_to(ROOT)}")
