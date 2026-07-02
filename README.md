# UK Electricity Generation Mix — The Energy Transition (2009–2021)

Analysis of **226,000+ half-hourly readings** of Great Britain's electricity generation, using the open **ESPENI** dataset (Elexon / National Grid). The project quantifies how Britain's power mix changed over 13 years — the collapse of coal and the rise of wind and solar.

**Author:** Milind Yadav — MSc Data Analytics & BI, Royal Holloway, University of London
**Tools:** Python · pandas · NumPy · Matplotlib

---

## Key findings

| Source | 2012 | 2020 | Change |
|--------|------|------|--------|
| **Coal** | 43.8% | **1.7%** | Near-total collapse |
| **Wind** | 5.6% | **27.8%** | ~5× growth |
| **Solar** | 0.4% | 4.7% | From zero to meaningful |
| **Gas** | 26.5% | 37.3% | Remained the backbone |
| **Nuclear** | 21.1% | 18.6% | Broadly steady |

- **The "coal cliff": coal fell from 26% (2015) to 9.9% (2016)** in a single year — driven by the carbon price floor and plant closures.
- Coal dropped below **5% in 2019** and below **2% in 2020**.
- By 2020, **wind + solar reached 32.5%** of generation — versus coal's 1.7%.
- **Gas did not fade** — it stayed at 37–43% throughout, the consistent backbone of the grid. The transition so far is "coal → renewables," not "fossil fuels → renewables."

---

## The charts

**1. Generation mix, 2009–2021**
![Generation mix](01_generation_mix_2009_2021.png)

**2. The crossover — coal vs wind + solar**
![Crossover](02_coal_vs_renewables_crossover.png)

---

## Data

- **Dataset:** ESPENI (Elexon Sheffield Power Estimate / National Infrastructure) — published by Dr Grant Wilson, University of Birmingham, on Zenodo and updated regularly.
- **Coverage:** Nov 2008 – Oct 2021, half-hourly (48 settlement periods/day).
- **Rows:** 226,276 · **Columns:** 26 (generation by fuel type + interconnector flows).
- **Quality:** < 0.15% missing values, no duplicate timestamps.

> Note: this analysis uses a snapshot ending Oct 2021. The live ESPENI dataset extends to the present — re-running `espeni_analysis.py` on the latest file updates every figure automatically.

---

## How to run

```bash
pip install pandas numpy matplotlib
python espeni_analysis.py
```

Charts are written to `charts/`.

---

## Method

1. **Load & parse** the raw half-hourly CSV; convert UTC timestamps.
2. **Group** raw fuel columns into clean categories (e.g. Gas = CCGT + OCGT; Wind = transmission + embedded).
3. **Aggregate** to annual totals and compute each source's **share of generation**.
4. **Visualise** the transition as a stacked-area mix and a coal-vs-renewables crossover.

---

## Next steps
- Power BI version of the dashboard (interactive).
- Extend to the latest ESPENI release (through 2024+).
- Half-hourly seasonality & demand-pattern analysis.

---

*Built as a portfolio project in UK energy data analytics.*
