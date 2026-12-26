# Table guide

Each of the 548 rows in [data.csv](data.csv) corresponds to the same object in [records.json](records.json). UTF-8, decimal point, comma separator. Empty cells represent unavailable values. Percentages are in units of 1%, so 12 means 12%. Percentage-point differences compare two rates.

| Field | Meaning |
| --- | --- |
| `month` | Effective month |
| `fuel` | Fuel grade |
| `aed_litre` | AED per litre |
| `fill_50l_aed` | AED for 50 litres |
| `monthly_change_aed` | Difference from previous month for 50 litres, AED |
| `annual_change_aed` | Difference from same month last year for 50 litres, AED |
| `per_100km_at_8l_aed` | AED at 8 L per 100 km for 100 km |
| `per_1500km_at_8l_aed` | AED at 8 L per 100 km for 1,500 km |

## Supplementary files

[Definitions and denominators](analysis/README.md) · [Machine-readable inventory](tables.json)

### [july-october](analysis/july-october.csv) · 40 rows

`fuel`, `km_moved`, `july_km`, `october_km`, `cost_2022_aed`, `cost_2026_aed`, `gap_aed`

### [mileage](analysis/mileage.csv) · 48 rows

`fuel`, `km_per_month`, `litres_per_100km`, `litres_per_year`, `cost_2022_aed`, `cost_2025_aed`, `cost_2026_aed`

### [rolling](analysis/rolling.csv) · 504 rows

`fuel`, `start`, `end`, `fuel_aed`, `rank_by_cost`

### [timing](analysis/timing.csv) · 528 rows

`fuel`, `from_month`, `to_month`, `base_gap_aed`, `gap_change_aed_per_km`, `first_km_to_reverse`

### [years](analysis/years.csv) · 44 rows

`fuel`, `year`, `fuel_aed`, `q1_aed`, `q2_aed`, `q3_aed`, `q4_aed`, `min_refill_aed`, `max_refill_aed`, `january_rate_aed`, `difference_aed`, `rank_by_cost`
