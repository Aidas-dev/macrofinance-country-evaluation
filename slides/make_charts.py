"""Charts for the Case 2 deck.

Reads results/case2_results.json and data/raw/case2_indicators.csv, and
writes monochrome PNGs to slides/assets/.
"""
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import polars as pl

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "slides" / "assets"
RESULTS = ROOT / "results" / "case2_results.json"
RAW = ROOT / "data" / "raw" / "case2_indicators.csv"

plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "text.color": "black",
    "axes.edgecolor": "black",
    "axes.labelcolor": "black",
    "xtick.color": "black",
    "ytick.color": "black",
    "axes.facecolor": "white",
    "figure.facecolor": "white",
    "axes.grid": True,
    "grid.color": "#dddddd",
    "grid.linewidth": 0.6,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.size": 11,
})
GRAY = "#555555"
LIGHT = "#9A9A9A"
BLACK = "black"
DPI = 220

res = json.loads(RESULTS.read_text(encoding="utf-8"))
df = pl.read_csv(RAW)
vals = {row["indicator"]: row for row in df.iter_rows(named=True)}


def savefig(fig, name: str, pad: float = 0.12) -> None:
    fig.savefig(
        ASSETS / f"{name}.png",
        dpi=DPI,
        bbox_inches="tight",
        pad_inches=pad,
        facecolor="white",
    )
    plt.close(fig)


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)

    # 1. Inflation: core plus energy, before and latest.
    before_hicp = vals["hicp_inflation_pct"]["before"]
    before_core = vals["core_inflation_pct"]["before"]
    latest_hicp = vals["hicp_inflation_pct"]["latest"]
    latest_core = vals["core_inflation_pct"]["latest"]
    core = [before_core, latest_core]
    energy = [before_hicp - before_core, latest_hicp - latest_core]
    y = [0, 1]
    fig, ax = plt.subplots(figsize=(4.5, 2.8))
    ax.barh(y, core, color="white", edgecolor=BLACK, linewidth=1.2)
    ax.barh(y, energy, left=core, color=BLACK, edgecolor=BLACK, linewidth=1.2)
    for i in y:
        ax.text(core[i] / 2, i, f"Core {core[i]:.1f}", ha="center", va="center", fontsize=10)
        if energy[i] > 0.5:
            ax.text(
                core[i] + energy[i] / 2,
                i,
                f"Energy {energy[i]:.1f}",
                ha="center",
                va="center",
                fontsize=10,
                color="white",
            )
        ax.text(core[i] + energy[i] + 0.12, i, f"{core[i] + energy[i]:.1f}%", va="center", fontsize=12)
    ax.axvline(2.0, color=GRAY, linestyle="--", linewidth=1)
    ax.text(
        2.0,
        1.62,
        "2% target",
        ha="center",
        va="center",
        fontsize=8,
        color=GRAY,
        bbox=dict(facecolor="white", edgecolor="none", pad=1.0),
    )
    ax.set_yticks(y)
    ax.set_yticklabels(["Before", "Latest"], fontsize=9)
    ax.set_xlim(0, 8.6)
    ax.set_ylim(-0.5, 1.8)
    ax.set_xlabel("Headline inflation, %", fontsize=9)
    ax.tick_params(axis="x", labelsize=8)
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    savefig(fig, "inflation")

    # 2. Taylor rule: deposit rate against two benchmarks.
    taylor = res["taylor"]
    fig, ax = plt.subplots(figsize=(4.5, 3.9))
    labels = ["Deposit rate", "Taylor, core", "Taylor, headline"]
    values = [taylor["deposit_pct"], taylor["core_pct"], taylor["headline_pct"]]
    ax.barh(labels, values, color=[BLACK, "white", "white"], edgecolor=BLACK, linewidth=1.2)
    for y, value in enumerate(values):
        ax.text(value + 0.2, y, f"{value:.1f}%", va="center", fontsize=10)
    ax.axvline(taylor["deposit_pct"], color=GRAY, linestyle="--", linewidth=1)
    ax.set_xlim(0, 11)
    ax.set_xlabel("Policy rate, %")
    ax.grid(axis="y", visible=False)
    fig.tight_layout()
    savefig(fig, "taylor")

    # 3. Debt path: baseline, A and B over ten years.
    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    years = list(range(1, 11))
    base = res["baseline"]["debt_path_pct_gdp"]
    a = res["options"]["A"]["debt_path_pct_gdp"]
    b = res["options"]["B"]["debt_path_pct_gdp"]
    ax.plot(years, base, color=LIGHT, linestyle="--", linewidth=1.6, label="No new measure")
    ax.plot(
        years,
        b,
        color=GRAY,
        linestyle="-",
        linewidth=2.0,
        marker="o",
        markersize=4,
        label="B: targeted transfers",
    )
    ax.plot(
        years,
        a,
        color=BLACK,
        linestyle="-",
        linewidth=2.0,
        marker="s",
        markersize=4,
        label="A: universal cap",
    )
    for path, dy, va in ((base, -6, "top"), (b, 6, "bottom"), (a, 0, "center")):
        ax.annotate(
            f"{path[-1]:.1f}%",
            (10, path[-1]),
            xytext=(6, dy),
            textcoords="offset points",
            fontsize=9,
            ha="left",
            va=va,
        )
    ax.set_xlim(0.5, 11.6)
    ax.set_ylim(38, 72)
    ax.set_xticks(years)
    ax.set_xlabel("Years")
    ax.set_ylabel("Debt, % of GDP")
    ax.legend(frameon=False, loc="upper left", fontsize=9)
    fig.tight_layout()
    savefig(fig, "debt_path")

    # 4. Oil path: before the shock, the peak and next year.
    news = res["breaking_news"]
    fig, ax = plt.subplots(figsize=(4.2, 3.9))
    oil = [
        vals["brent_oil_usd_bbl"]["before"],
        vals["brent_oil_usd_bbl"]["latest"],
        news["oil_next_year_usd"],
    ]
    ax.plot([0, 1, 2], oil, color=BLACK, marker="o", linewidth=2)
    for x, value in enumerate(oil):
        ax.text(x, value + 3, f"${value:.0f}", ha="center", fontsize=10)
    ax.axhline(oil[0], color=GRAY, linestyle="--", linewidth=1)
    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(["Before shock", "Peak", "Next year"])
    ax.set_ylabel("Brent, $/bbl")
    ax.set_ylim(60, 130)
    fig.tight_layout()
    savefig(fig, "oil_path")

    print("charts written to slides/assets")


if __name__ == "__main__":
    main()
