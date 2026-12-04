"""Case 2: Pain at the Pump - initial quantitative assessment.

Computes the output gap, a Taylor-rule benchmark, the energy contribution to
inflation, and the fiscal cost, output, inflation and debt impact of the two
policy options. Writes results/case2_results.json, which the deck reads.
"""
from __future__ import annotations

import json
from pathlib import Path

import polars as pl

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "case2_indicators.csv"
OUT = ROOT / "results" / "case2_results.json"

# Assumptions (documented in the deck notes).
POTENTIAL_QOQ = 0.5       # % per quarter, about 2% a year
R_STAR = 0.5              # % neutral real rate
INFLATION_TARGET = 2.0    # %
DEPOSIT_RATE = 2.5        # % ECB deposit rate after the hike
NOMINAL_RATE = 2.5        # % average rate on public debt
NOMINAL_GROWTH = 2.0      # % medium-term nominal GDP growth
BASE_DEFICIT = 2.0        # % of GDP, total deficit before the option
BASE_DEBT = 40.0          # % of GDP

OPTIONS = {
    "A": {"cost": 2.0, "multiplier": 0.4, "inflation_pp": 0.5, "ecb_hike_bp": 100},
    "B": {"cost": 0.5, "multiplier": 0.6, "inflation_pp": 0.2, "ecb_hike_bp": 50},
}

INDICATORS = [
    ("brent_oil_usd_bbl", "Brent oil, $/bbl", 0),
    ("hicp_inflation_pct", "HICP inflation, %", 1),
    ("core_inflation_pct", "Core inflation, %", 1),
    ("real_gdp_qoq_pct", "Real GDP growth, % q-o-q", 1),
    ("inflation_expectations_1y_pct", "1-year inflation expectations, %", 0),
    ("deficit_pct_gdp", "Deficit, % of GDP", 1),
    ("public_debt_pct_gdp", "Public debt, % of GDP", 0),
]


def fmt(value: float, decimals: int) -> str:
    return f"{value:.{decimals}f}"


def debt_path(cost_pct_gdp: float, cost_years: int) -> list[float]:
    """Ten-year debt path; the deficit is total, so interest is netted out.

    Option A has no end date, so its cost applies every year. Option B lasts
    12 months, so its cost applies in year one only.
    """
    debt = BASE_DEBT
    path = []
    for year in range(1, 11):
        interest = NOMINAL_RATE / 100 * debt
        cost = cost_pct_gdp if year <= cost_years else 0.0
        primary_deficit = BASE_DEFICIT - interest + cost
        debt = debt * (1 + NOMINAL_RATE / 100) / (1 + NOMINAL_GROWTH / 100) + primary_deficit
        path.append(round(debt, 1))
    return path


def main() -> None:
    df = pl.read_csv(RAW)
    vals = {row["indicator"]: row for row in df.iter_rows(named=True)}

    hicp = vals["hicp_inflation_pct"]["latest"]
    core = vals["core_inflation_pct"]["latest"]
    growth = vals["real_gdp_qoq_pct"]["latest"]
    oil_before = vals["brent_oil_usd_bbl"]["before"]
    oil_latest = vals["brent_oil_usd_bbl"]["latest"]

    gap = growth - POTENTIAL_QOQ
    taylor_headline = R_STAR + hicp + 0.5 * (hicp - INFLATION_TARGET) + 0.5 * gap
    taylor_core = R_STAR + core + 0.5 * (core - INFLATION_TARGET) + 0.5 * gap
    oil_change = (oil_latest / oil_before - 1) * 100
    energy_contrib = hicp - core

    oil_next_year = 90.0
    oil_vs_peak = (oil_next_year / oil_latest - 1) * 100
    oil_vs_pre = (oil_next_year / oil_before - 1) * 100

    baseline = debt_path(0.0, 0)
    options = {}
    for key, spec in OPTIONS.items():
        # Option A has no end date; Option B lasts 12 months.
        cost_years = 10 if key == "A" else 1
        path = debt_path(spec["cost"], cost_years)
        options[key] = {
            "name": "Universal cap" if key == "A" else "Targeted transfers",
            "cost_pct_gdp": spec["cost"],
            "deficit_pct_gdp": BASE_DEFICIT + spec["cost"],
            "debt_1y_pct_gdp": path[0],
            "debt_2y_pct_gdp": path[1],
            "debt_10y_pct_gdp": path[9],
            "debt_path_pct_gdp": path,
            "output_pct_gdp": round(spec["cost"] * spec["multiplier"], 1),
            "inflation_pp": spec["inflation_pp"],
            "ecb_hike_bp": spec["ecb_hike_bp"],
        }

    indicators = []
    for key, name, decimals in INDICATORS:
        row = vals[key]
        indicators.append(
            {
                "name": name,
                "before": fmt(row["before"], decimals),
                "latest": fmt(row["latest"], decimals),
            }
        )

    a, b = options["A"], options["B"]
    display = {
        "oil_change": f"{oil_change:+.0f}%",
        "hicp": f"{hicp:.1f}%",
        "core": f"{core:.1f}%",
        "gdp": f"{growth:.1f}%",
        "expectations": f"{vals['inflation_expectations_1y_pct']['latest']:.0f}%",
        "output_gap": f"{gap:+.1f}%",
        "taylor_headline": f"{taylor_headline:.1f}%",
        "taylor_core": f"{taylor_core:.1f}%",
        "deposit": f"{DEPOSIT_RATE:.1f}%",
        "energy_contrib": f"{energy_contrib:.1f} pp",
        "a_cost": f"{a['cost_pct_gdp']:.1f}%",
        "a_deficit": f"{a['deficit_pct_gdp']:.1f}%",
        "a_debt_1y": f"{a['debt_1y_pct_gdp']:.1f}%",
        "a_debt_10y": f"{a['debt_10y_pct_gdp']:.1f}%",
        "a_output": f"{a['output_pct_gdp']:+.1f}%",
        "a_inflation": f"{a['inflation_pp']:+.1f} pp",
        "a_hike": f"+{a['ecb_hike_bp']} bp",
        "b_cost": f"{b['cost_pct_gdp']:.1f}%",
        "b_deficit": f"{b['deficit_pct_gdp']:.1f}%",
        "b_debt_1y": f"{b['debt_1y_pct_gdp']:.1f}%",
        "b_debt_10y": f"{b['debt_10y_pct_gdp']:.1f}%",
        "b_output": f"{b['output_pct_gdp']:+.1f}%",
        "b_inflation": f"{b['inflation_pp']:+.1f} pp",
        "b_hike": f"+{b['ecb_hike_bp']} bp",
        "oil_next_year": f"${oil_next_year:.0f}",
        "oil_vs_peak": f"{oil_vs_peak:+.0f}%",
        "oil_vs_pre": f"{oil_vs_pre:+.1f}%",
        "wage": "12%",
    }

    result = {
        "case": "Case 2: Pain at the Pump",
        "date": "4 December 2026",
        "assumptions": {
            "potential_growth_qoq_pct": POTENTIAL_QOQ,
            "r_star_pct": R_STAR,
            "inflation_target_pct": INFLATION_TARGET,
            "deposit_rate_pct": DEPOSIT_RATE,
            "nominal_interest_rate_pct": NOMINAL_RATE,
            "nominal_gdp_growth_pct": NOMINAL_GROWTH,
            "base_deficit_pct_gdp": BASE_DEFICIT,
            "base_debt_pct_gdp": BASE_DEBT,
        },
        "indicators": indicators,
        "output_gap": {
            "potential_qoq_pct": POTENTIAL_QOQ,
            "gap_pct": round(gap, 1),
            "label": "Negative, close to zero",
        },
        "taylor": {
            "headline_pct": round(taylor_headline, 2),
            "core_pct": round(taylor_core, 2),
            "deposit_pct": DEPOSIT_RATE,
            "gap_headline_pp": round(taylor_headline - DEPOSIT_RATE, 2),
            "stance": "Too loose",
        },
        "energy": {
            "oil_change_pct": round(oil_change, 1),
            "headline_contribution_pp": round(energy_contrib, 1),
        },
        "baseline": {
            "debt_1y_pct_gdp": baseline[0],
            "debt_2y_pct_gdp": baseline[1],
            "debt_10y_pct_gdp": baseline[9],
            "debt_path_pct_gdp": baseline,
        },
        "options": options,
        "breaking_news": {
            "oil_next_year_usd": oil_next_year,
            "oil_vs_peak_pct": round(oil_vs_peak, 1),
            "oil_vs_pre_shock_pct": round(oil_vs_pre, 1),
            "wage_settlement_pct": 12.0,
            "expectations_pct": vals["inflation_expectations_1y_pct"]["latest"],
        },
        "recommendation": {
            "option": "B",
            "size_pct_gdp": b["cost_pct_gdp"],
            "duration_months": 12,
            "sunset": True,
            "change_after_news": "Keep B, narrow targeting, review at six months",
        },
        "display": display,
        "options_table": [
            {"metric": "Cost, % of GDP", "a": display["a_cost"], "b": display["b_cost"]},
            {"metric": "Deficit after, % of GDP", "a": display["a_deficit"], "b": display["b_deficit"]},
            {"metric": "Debt after 1 year, % of GDP", "a": display["a_debt_1y"], "b": display["b_debt_1y"]},
            {"metric": "Debt after 10 years, % of GDP", "a": display["a_debt_10y"], "b": display["b_debt_10y"]},
            {"metric": "Output effect, % of GDP", "a": display["a_output"], "b": display["b_output"]},
            {"metric": "Inflation effect", "a": display["a_inflation"], "b": display["b_inflation"]},
            {"metric": "ECB response (scenario)", "a": display["a_hike"], "b": display["b_hike"]},
        ],
        "impacts_table": [
            {"metric": "Output, % of GDP", "a": display["a_output"], "b": display["b_output"]},
            {"metric": "Inflation", "a": display["a_inflation"], "b": display["b_inflation"]},
            {"metric": "Deficit, % of GDP", "a": display["a_deficit"], "b": display["b_deficit"]},
            {"metric": "Debt after 1 year, % of GDP", "a": display["a_debt_1y"], "b": display["b_debt_1y"]},
            {"metric": "Debt after 10 years, % of GDP", "a": display["a_debt_10y"], "b": display["b_debt_10y"]},
        ],
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"output gap: {gap:+.1f}%")
    print(f"Taylor: headline {taylor_headline:.2f}%, core {taylor_core:.2f}%, deposit {DEPOSIT_RATE:.1f}%")
    print(f"oil change: {oil_change:+.1f}%")
    print(f"debt path baseline: {baseline}")
    print(f"Option A: {options['A']}")
    print(f"Option B: {options['B']}")
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
