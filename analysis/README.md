# Checking the fuel comparisons

From the repository root, run `python3 analysis/rebuild.py --check` with Python 3.9 or later. This offline check reads [data.csv](../data.csv), recalculates the refill, monthly and annual changes and distance costs for all 548 observations and compares all five supplementary tables and the [chart](peaks.svg) byte for byte. Omit `--check` to regenerate them.

The underlying UAE Fuel Price Committee announcements are documented in Taza’s [price register](https://github.com/taza-ae/uae-fuel-prices/blob/af8f19fbb9633ca66266c7383105ecb3e48f6ec8/data/prices.csv). The root script separately verifies that source. Amounts use decimal arithmetic. Costs are nominal AED. A scenario assigns each litre to the month of travel.

## Reading the files

- [years.csv](years.csv) gives 11 calendar years per fuel at 120 litres per month. The January budget is 1,440 litres at January’s price. The difference is the observed-price scenario less this flat budget. Refill extrema refer to 50 litres.
- [rolling.csv](rolling.csv) gives 126 overlapping twelve-month windows per fuel using the same volumes. Start and end months are inclusive. In both files a rank of one means the highest cost within a fuel, with ties sharing a rank.
- [mileage.csv](mileage.csv) gives three distances and four consumption rates for each fuel. Kilometres and consumption are constant within a row.
- [timing.csv](timing.csv) compares 2026 minus 2022, moving kilometres in both years from month A to month B. Each of the 132 ordered pairs per fuel starts with 1,500 km per month. The cost gap changes by 0.08 times the difference between the two years’ B-minus-A price spreads per kilometre. A blank threshold means moving up to all 1,500 km cannot strictly reverse the order.
- [july-october.csv](july-october.csv) computes both annual totals directly from monthly distances. Four decimal places show the precise crossing. For Special 95 the annual difference equals −104.40 + 0.2072 times the distance moved. Compare the first whole kilometre that reverses the ranking with the kilometre immediately before it.

The timing exercise compares historical price schedules. It does not predict price changes or assume different fuels are interchangeable.
