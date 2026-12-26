# The UAE petrol bill that depends on when you drive

Aug 2015 – Dec 2026 · Taza

## Main sample

Multiply each published price by 50 for a standard refill, by 8 for 100 km and by 120 for 1,500 km. Calculate the refill difference for the same fuel against the preceding month and the same calendar month a year earlier, using decimal arithmetic. The first month and first year have blank comparisons where no earlier value exists. Each grade is a separate scenario.

Source: Taza (https://taza.ae), uae-fuel-prices. The [month-by-month source register](https://github.com/taza-ae/uae-fuel-prices/blob/main/data/prices.csv) includes publication, archive and cross-check links. [December 2026 announcement coverage](https://www.thenationalnews.com/business/energy/2026/11/30/uae-slashes-petrol-prices-by-more-than-20-for-december/).

## Replication

From the repository root, run these commands with Python 3.9 or later and a current system time zone database. The scripts obtain only the source files they require. Instructions for local copies and supplementary tests are in [analysis/README.md](analysis/README.md).

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

The main build checks each input against [the pinned checksums](sources.json). Use `--inputs /path/to/parent` with `build.py` to read previously downloaded input repositories. Rebuilding from a later revision requires a new review of the selection and its coverage. The reference outputs include every row, even when the main chart shows only a subset.

## Interpretation

All values use nominal advertised pump prices in the given month. The distance examples assume constant consumption. Vehicle choice, traffic, parking and tolls change a driver’s actual budget.

What if I have a smaller tank?

Multiply the AED per litre figure by the litres you actually buy. A nominal 50-litre tank may still have fuel in it at the pump.

## Detailed checks

Checking the fuel comparisons · [Calculations, input files and field notes](analysis/README.md) · [Reuse conditions](NOTICE.md)
