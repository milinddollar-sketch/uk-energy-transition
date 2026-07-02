"""
UK Electricity Generation Mix — The Energy Transition (2009-2021)
================================================================
Analysis of the open ESPENI dataset (Elexon / National Grid): 226,000+
half-hourly readings of GB electricity generation by fuel type.

Author: Milind Yadav — MSc Data Analytics & BI, Royal Holloway, University of London

Usage:
    pip install pandas numpy matplotlib
    python espeni_analysis.py            # expects espeni_raw.csv in the same folder

Outputs:
    charts/01_generation_mix_2009_2021.png
    charts/02_coal_vs_renewables_crossover.png
    prints the yearly generation-share table to the console
"""

import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

# ---------------------------------------------------------------------------
# Config
# ---------------------------------------------------------------------------
CSV_PATH = "espeni_raw.csv"        # point this at the latest ESPENI file
OUT_DIR = "charts"
CAPTION = ("Source: ESPENI dataset (Elexon / National Grid) · "
           "226,000+ half-hourly readings · Analysis by Milind Yadav")

# Raw fuel columns grouped into clean, human-readable categories.
GROUPS = {
    "Coal":    ["POWER_ELEXM_COAL_MW"],
    "Gas":     ["POWER_ELEXM_CCGT_MW", "POWER_ELEXM_OCGT_MW"],
    "Nuclear": ["POWER_ELEXM_NUCLEAR_MW"],
    "Wind":    ["POWER_ELEXM_WIND_MW", "POWER_NGEM_EMBEDDED_WIND_GENERATION_MW"],
    "Solar":   ["POWER_NGEM_EMBEDDED_SOLAR_GENERATION_MW"],
    "Biomass": ["POWER_ELEXM_BIOMASS_POSTCALC_MW"],
    "Hydro":   ["POWER_ELEXM_NPSHYD_MW"],
    "Other":   ["POWER_ELEXM_OIL_MW", "POWER_ELEXM_PS_MW",
                "POWER_ELEXM_OTHER_POSTCALC_MW"],
}
COLORS = {"Coal": "#3d3d3d", "Gas": "#e07b39", "Nuclear": "#9b59b6",
          "Wind": "#2e86c1", "Solar": "#f1c40f", "Biomass": "#27ae60",
          "Hydro": "#16a2b8", "Other": "#bbbbbb"}


# ---------------------------------------------------------------------------
# 1. Load & clean
# ---------------------------------------------------------------------------
def load(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    df["dt"] = pd.to_datetime(df["ELEXM_utc"], utc=True, errors="coerce")
    df["year"] = df["dt"].dt.year
    for name, cols in GROUPS.items():
        df[name] = df[cols].sum(axis=1, min_count=1)
    return df


# ---------------------------------------------------------------------------
# 2. Annual generation share
# ---------------------------------------------------------------------------
def yearly_share(df: pd.DataFrame, start=2009, end=2021) -> pd.DataFrame:
    gen = list(GROUPS.keys())
    yr = df[(df.year >= start) & (df.year <= end)].groupby("year")[gen].sum()
    return yr.div(yr.sum(axis=1), axis=0) * 100


# ---------------------------------------------------------------------------
# 3. Charts
# ---------------------------------------------------------------------------
def chart_mix(share: pd.DataFrame, out: str):
    order = ["Coal", "Gas", "Nuclear", "Wind", "Solar", "Biomass", "Hydro", "Other"]
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    ax.stackplot(share.index, [share[o] for o in order],
                 labels=order, colors=[COLORS[o] for o in order], alpha=0.92)
    ax.set_xlim(share.index.min(), share.index.max())
    ax.set_ylim(0, 100)
    ax.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax.set_title("How Britain's electricity changed: generation mix, 2009-2021",
                 fontsize=15, fontweight="bold", pad=14)
    ax.set_ylabel("Share of generation")
    ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), frameon=False, fontsize=10)
    fig.text(0.5, -0.01, CAPTION, ha="center", fontsize=8.5, color="#777")
    plt.tight_layout()
    plt.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close()


def chart_crossover(share: pd.DataFrame, out: str):
    ws = share["Wind"] + share["Solar"]
    fig, ax = plt.subplots(figsize=(11, 6.2), dpi=160)
    ax.plot(share.index, share["Coal"], color="#3d3d3d", lw=3, marker="o", ms=5, label="Coal")
    ax.plot(share.index, ws, color="#2e86c1", lw=3, marker="o", ms=5, label="Wind + Solar")
    ax.axvspan(2015, 2016, color="#f9e79f", alpha=0.35)
    ax.annotate("Coal cliff:\n26% -> 10% in one year\n(2015->2016)",
                xy=(2016, 9.9), xytext=(2016.4, 33), fontsize=9.5, color="#3d3d3d",
                arrowprops=dict(arrowstyle="->", color="#3d3d3d"))
    ax.set_xlim(share.index.min(), share.index.max())
    ax.set_ylim(0, 50)
    ax.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax.set_title("The crossover: coal collapses as wind & solar surge (UK, 2009-2021)",
                 fontsize=15, fontweight="bold", pad=14)
    ax.set_ylabel("Share of generation")
    ax.grid(axis="y", ls=":", color="#ccc")
    ax.legend(frameon=False, fontsize=11, loc="upper center")
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    fig.text(0.5, -0.01, CAPTION, ha="center", fontsize=8.5, color="#777")
    plt.tight_layout()
    plt.savefig(out, bbox_inches="tight", facecolor="white")
    plt.close()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    df = load(CSV_PATH)
    print(f"Loaded {len(df):,} rows | {df['dt'].min()} -> {df['dt'].max()}")

    share = yearly_share(df)
    print("\nGeneration share by year (%):")
    print(share[["Coal", "Gas", "Nuclear", "Wind", "Solar", "Biomass"]].round(1).to_string())

    chart_mix(share, f"{OUT_DIR}/01_generation_mix_2009_2021.png")
    chart_crossover(share, f"{OUT_DIR}/02_coal_vs_renewables_crossover.png")
    print(f"\nCharts written to {OUT_DIR}/")


if __name__ == "__main__":
    main()
