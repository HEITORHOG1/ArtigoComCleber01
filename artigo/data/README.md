# Aggregated dataset — Bow-Tie risk assessment of premature RE adoption

This directory holds the aggregated, anonymised dataset that supports the
findings reported in the JQME submission *"From 62 % to 94 % Availability:
A Bow-Tie Risk Assessment of Sequential vs. Simultaneous Implementation of
World-Class Maintenance Practices."*

The dataset is the **aggregated** form of the underlying CMMS extracts.
Raw equipment-level records and individual interview transcripts are
withheld under the case organisation's anonymity agreement; aggregated
indicators sufficient to reproduce every figure, table and statistical
test in the manuscript are provided here.

## Files

| File | What it contains |
|---|---|
| `availability-quarterly.csv` | Equipment availability at the four quarterly checkpoints + baseline (5 rows). Source for Figure 1 and Table 2 of the article. |
| `tukey-hsd.csv` | Tukey HSD post-hoc comparisons of mean availability across phases, with 95 % CIs and adjusted p-values. Source for Table 3 of the article. |
| `roi-by-line.csv` | ROI and payback by foundational line + programme total. Source for Table 4 of the article. |
| `investment-summary.csv` | Investment breakdown by category (training, internal time, tools, spare parts). Sums to R$ 4,412,500. |
| `annual-benefits.csv` | Annual benefit breakdown by category. Sums to R$ 34,513,000 gross / R$ 30,210,500 net. |
| `service-orders.csv` | Service-order counts by type (preventive/corrective/predictive) over the twelve-month observation window. |
| `phase-calendar.csv` | Calendar mapping of the four quarterly phases to the foundational Pyramid lines. |

## Notes on the statistical structure

- Total observations: **N = 64** (16 per quarterly phase × 4 phases).
- ANOVA: F(3, 60) = 47.83, p < 0.001.
- Assumption checks: Shapiro-Wilk W = 0.967 (p = 0.142); Levene F = 1.847
  (p = 0.148); both satisfied at α = 0.05.
- Linear regression with production-line fixed effects reproduces the per-line
  contributions within the Tukey CIs reported in `tukey-hsd.csv`.

## Data provenance

All values are extracted from the underlying CMMS of the case organisation
(twelve-month extract, January–December 2025) and from the financial records
of the maintenance department. The case organisation is a Brazilian
discrete-manufacturing plant (≈ 850 employees, three production lines,
23 critical equipment items). Identifying details are anonymised under the
data-access agreement governing the study.

## Citation

If you use this dataset, please cite the JQME article (citation withheld
during peer review).

## Licence

Released under CC BY 4.0 once the article is in press; until then,
available for peer-review purposes only.
