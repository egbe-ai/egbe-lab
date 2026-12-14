"""Redraw the charts in ANALYSIS.MD and ANALYSIS-100.MD from planner-history/.

Run from any directory with Python 3.10 or later and Matplotlib installed:

    python figures.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent
SIZES = [len((HERE / "planner-history" / f"{n:03}.md").read_bytes().decode("utf-8"))
         for n in range(101)]
K = [size / 1000 for size in SIZES]

BLUE, RUST, INK, MUTED, GRID = "#185779", "#a44724", "#14283a", "#4e6069", "#dce4e7"
plt.rcParams.update({
    "font.family": ["Helvetica Neue", "Arial", "DejaVu Sans"], "font.size": 11,
    "text.color": INK, "axes.labelcolor": INK, "axes.edgecolor": "#b9c6cc",
    "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": "white",
    "axes.facecolor": "white", "savefig.dpi": 200,
})


def panel(fig, box, ymin, ymax, yticks, fmt="{:g}"):
    ax = fig.add_axes(box)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.set_ylim(ymin, ymax)
    ax.set_yticks(yticks)
    ax.set_yticklabels([fmt.format(t) for t in yticks])
    ax.tick_params(axis="y", length=0, pad=8)
    ax.grid(axis="y", color=GRID, lw=1)
    ax.set_axisbelow(True)
    return ax


def mark(ax, run, dx, dy, ha="left"):
    ax.plot([run], [K[run]], "o", ms=8, color=BLUE, mec="white", mew=2, zorder=4, clip_on=False)
    ax.annotate(f"{K[run]:.1f}", (run, K[run]), xytext=(dx, dy), textcoords="offset points",
                ha=ha, va="center", fontsize=12, weight="bold", color=INK)


def first_thirty():
    fig = plt.figure(figsize=(11.4, 6.25))
    fig.text(.087, .915, "Plan length by run", fontsize=22, weight="bold")
    fig.text(.087, .835, "Thousands of characters", fontsize=11.5, color=MUTED)
    ax = panel(fig, [.087, .15, .8, .65], 0, 84, [0, 20, 40, 60, 80])
    ax.plot(range(31), K[:31], color=BLUE, lw=2, solid_capstyle="round", zorder=3)
    ax.fill_between(range(31), K[:31], color=BLUE, alpha=.1, lw=0)
    mark(ax, 0, 6, 24)
    mark(ax, 10, -8, 13, "right")
    mark(ax, 20, -8, 13, "right")
    mark(ax, 30, 12, 0)
    ax.set_xlim(0, 30)
    ax.set_xticks(range(0, 31, 5))
    ax.set_xlabel("Run number", labelpad=12, fontsize=12)
    fig.savefig(HERE / "plan-growth.png")
    plt.close(fig)


def after_thirty():
    runs = list(range(30, 101))
    change = [(n, (SIZES[n] - SIZES[n - 1]) / 1000) for n in range(31, 101)]
    fig = plt.figure(figsize=(11.4, 7.1))
    fig.text(.093, .935, "Plan length across runs 030–100", fontsize=22, weight="bold")

    fig.text(.093, .875, "Length, thousands of characters", fontsize=11.5, weight="bold", color=MUTED)
    top = panel(fig, [.093, .47, .806, .38], 0, 320, [0, 100, 200, 300])
    top.plot(runs, K[30:], color=BLUE, lw=2, solid_capstyle="round", zorder=3)
    top.fill_between(runs, K[30:], color=BLUE, alpha=.1, lw=0)
    mark(top, 30, 8, 17)
    mark(top, 50, -6, 15, "right")
    mark(top, 75, -6, 15, "right")
    mark(top, 100, 12, 0)
    top.set_xlim(30, 100.5)
    top.tick_params(axis="x", length=0, labelbottom=False)
    top.spines["bottom"].set_visible(False)

    fig.text(.093, .385, "Change per run, thousands of characters", fontsize=11.5, weight="bold", color=MUTED)
    low = panel(fig, [.093, .165, .806, .195], -10.5, 8, [-10, -5, 0, 5])
    low.set_yticklabels(["−10", "−5", "0", "+5"])
    low.bar([n for n, d in change if d > 0], [d for n, d in change if d > 0], width=.56, color=BLUE, zorder=3)
    low.bar([n for n, d in change if d < 0], [d for n, d in change if d < 0], width=.56, color=RUST, zorder=3)
    low.plot([n for n, d in change if d == 0], [0] * sum(d == 0 for n, d in change), "o",
             ms=6, color=MUTED, mec="white", mew=1.5, zorder=4)
    low.axhline(0, color="#b9c6cc", lw=1, zorder=2)
    low.set_xlim(30, 100.5)
    low.set_xticks(range(30, 101, 10))
    low.set_xticklabels([f"{n:03}" for n in range(30, 101, 10)])
    low.set_xlabel("Run number", labelpad=8, fontsize=12)
    fig.text(.093, .03, "Blue bars are increases and brown bars are reductions. "
             "Gray dots mark runs 077 and 095, which left the plan unchanged.", fontsize=10, color=MUTED)
    fig.savefig(HERE / "analysis-100-growth.png")
    plt.close(fig)


if __name__ == "__main__":
    first_thirty()
    after_thirty()
