<p align="center"><a href="https://taza.ae/research/studies/uae-fuel-tank-cost/?utm_source=github&utm_medium=referral&utm_campaign=uae-fuel-tank-cost&utm_content=cover"><img src="cover.jpg" alt="At a steady 1,500 km per month, 2022 cost AED 104.40 more than 2026 on Special 95. Moving 600 km from July to October in both years reversed the result." width="100%"></a></p>

# The UAE petrol bill that depends on when you drive

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669078.svg)](https://doi.org/10.5281/zenodo.25669078) &nbsp; **Aug 2015 – Dec 2026** · [Read the study on Taza](https://taza.ae/research/studies/uae-fuel-tank-cost/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/uae-fuel-tank-cost/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/uae-fuel-tank-cost) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

A 50-litre refill of Special 95 in the UAE fell **AED 44 in December 2026**, the biggest monthly drop in 137 months of prices. The same refill still cost AED 29 more than a year earlier. At AED 158, it had come almost exactly back to the December 2022 price of AED 159.

Over the whole year, which was more expensive to drive in, 2022 or 2026? At 1,500 km every month and 8 litres per 100 km, **2022 cost AED 104.40 more**. Take the same annual distance, move 600 km of driving from July to October in both years, and **2026 cost AED 19.92 more**.

The difference comes down to when each year’s most expensive tank arrived. We priced the same 18,000 km against every month of the UAE Fuel Price Committee’s announcements, then tried every possible pair of months to see how easily the result could change.

[Annual and quarterly costs](analysis/years.csv) · [Every rolling year](analysis/rolling.csv) · [Change the mileage](analysis/mileage.csv) · [Change the months](analysis/timing.csv) · [All monthly prices](data.csv)

## A July peak and an October peak

![Monthly Special 95 costs for 50 litres in the UAE. July 2022 reached AED 226. October 2026 reached AED 214. The lines meet in May and nearly meet in December.](analysis/peaks.svg)

In July, the 2022 refill cost **AED 61.50 more** than in 2026. In October, it cost **AED 68 less**. For anyone who drives less in summer and makes up the distance in autumn, those two price gaps work in the same direction.

| Special 95 for 1,500 km each month | 2022, AED | 2025, AED | 2026, AED | 2026 minus 2022 |
|---|---:|---:|---:|---:|
| January–March | 1,016.40 | 928.80 | 867.60 | −148.80 |
| April–June | 1,344.00 | 888.00 | 1,279.20 | −64.80 |
| July–September | 1,408.80 | 927.60 | 1,256.40 | −152.40 |
| October–December | 1,116.00 | 930.00 | 1,377.60 | +261.60 |
| **Full year** | **4,885.20** | **3,674.40** | **4,780.80** | **−104.40** |

At the end of August the 2026 bill was AED 412.80 below the same eight months of 2022. September, October and November closed AED 310.80 of that gap. December’s two prices were just two fils per litre apart.

The comparison with **2025** is far less delicate. The final three months of 2026 alone cost AED 447.60 more than the same quarter a year earlier. Across the year the increase was **AED 1,106.40, or 30.1%**, even though the first quarter was cheaper.

## How much driving would have to move?

Start with 1,500 km in July and another 1,500 in October. Move some of July’s distance to October and leave the other ten months untouched. Apply that exact calendar to both years.

| July km | October km | Annual km | 2022 cost, AED | 2026 cost, AED | 2026 minus 2022 |
|---:|---:|---:|---:|---:|---:|
| 1,500 | 1,500 | 18,000 | 4,885.20 | 4,780.80 | −104.40 |
| 1,250 | 1,750 | 18,000 | 4,853.20 | 4,800.60 | −52.60 |
| 1,000 | 2,000 | 18,000 | 4,821.20 | 4,820.40 | −0.80 |
| 900 | 2,100 | 18,000 | 4,808.40 | 4,828.32 | +19.92 |
| 500 | 2,500 | 18,000 | 4,757.20 | 4,860.00 | +102.80 |

Moving 100 km moves eight litres of purchases. In 2022 those litres drop from AED 4.52 to AED 2.92 apiece, cutting AED 12.80 from the bill. In 2026 the price rises from AED 3.29 to AED 4.28, adding AED 7.92. The gap between the bills shifts by **AED 20.72 per 100 km**.

At 500 km the two bills are just 80 fils apart. [The first whole kilometre that reverses the order is 504](analysis/july-october.csv). At that point the difference is under three fils, well within the variation a driver would see from traffic alone. The useful finding is how little of an 18,000 km year needs to move to make the two years effectively equal.

We tested **132 directions** per fuel, from each month to each of the other eleven. In 25 cases the Special 95 ranking can reverse within the available 1,500 km. July to October takes the fewest kilometres. Next come July to November at 631 km and March to October at 653 km. These are comparisons of historical schedules. No fuel storage or advance purchases enter the calculation.

## How much would a January budget miss?

At the January 2026 rate of AED 2.42 per litre, twelve months of 120 litres would have cost AED 3,484.80. By December that budget was **AED 1,296 short**, the largest shortfall in the 11 complete calendar years. In 2020 the same approach would have left AED 355.20 unspent.

| Year | Cheapest 50 L, AED | Dearest 50 L, AED | Annual cost, AED | Above or below January budget, AED |
|---|---:|---:|---:|---:|
| 2016 | 68.00 | 89.50 | 2,346.00 | +70.80 |
| 2017 | 87.50 | 102.00 | 2,712.00 | +120.00 |
| 2018 | 106.00 | 125.50 | 3,382.80 | +330.00 |
| 2019 | 92.00 | 121.00 | 3,054.00 | +332.40 |
| 2020 | 90.00 | 106.00 | 2,697.60 | −355.20 |
| 2021 | 90.00 | 134.50 | 3,279.60 | +687.60 |
| 2022 | 126.50 | 226.00 | 4,885.20 | +1,242.00 |
| 2023 | 133.50 | 166.50 | 4,281.60 | +436.80 |
| 2024 | 125.00 | 161.00 | 4,070.40 | +168.00 |
| 2025 | 123.00 | 133.00 | 3,674.40 | +74.40 |
| 2026 | 116.50 | 214.00 | 4,780.80 | +1,296.00 |

A lease or a new commute can start any month. Among all **126 consecutive twelve-month periods**, the most expensive for Special 95 ran from **March 2022 through February 2023**, at AED 4,915.20. The year ending December 2026 ranks seventh on that measure and second among calendar years. Several of the highest-cost windows cover many of the same months.

## Four fuels, one volume

Diesel breaks the pattern. At 1,440 litres it cost more in 2026 than in any other twelve-month window in the series. All three petrol grades peaked over the twelve months ending in February 2023.

| Fuel | December 2026, 50 L | 2022, 1,440 L | 2025, 1,440 L | 2026, 1,440 L | Change from 2025 |
|---|---:|---:|---:|---:|---:|
| E-Plus 91 | 154.50 | 4,780.80 | 3,567.60 | 4,672.80 | +31.0% |
| Special 95 | 158.00 | 4,885.20 | 3,674.40 | 4,780.80 | +30.1% |
| Super 98 | 164.00 | 5,050.80 | 3,840.00 | 4,945.20 | +28.8% |
| Diesel | 212.00 | 5,418.00 | 3,860.40 | 5,638.80 | +46.1% |

All amounts are nominal AED. The equal-volume comparison isolates posted prices. Actual fuel consumption varies by vehicle and route. The grades represent separate cases and may be incompatible with a given engine.

## Put a different commute into the table

For December 2026, **100 km at 8 L/100 km cost AED 25.28** on Special 95. A 40 km round trip on 22 working days would use 70.4 litres and cost AED 222.46. For an entire year at equal monthly mileage, scale the annual cost by monthly kilometres divided by 1,500 and consumption divided by eight.

| Monthly distance | Consumption | Litres per year | 2025, AED | 2026, AED |
|---:|---:|---:|---:|---:|
| 1,000 km | 6 L/100 km | 720 | 1,837.20 | 2,390.40 |
| 1,500 km | 8 L/100 km | 1,440 | 3,674.40 | 4,780.80 |
| 2,000 km | 6 L/100 km | 1,440 | 3,674.40 | 4,780.80 |
| 2,000 km | 10 L/100 km | 2,400 | 6,124.00 | 7,968.00 |

The two middle rows cost the same. Cutting consumption from eight to six litres per 100 km offsets an extra 500 km a month in this example. The [48 scenarios](analysis/mileage.csv) cover all four fuels. Tolls, parking, maintenance and ownership costs remain outside the figures.

## Method

Taza compiled UAE Fuel Price Committee announcements for August 2015 through December 2026. The [monthly source register](https://github.com/taza-ae/uae-fuel-prices/blob/af8f19fbb9633ca66266c7383105ecb3e48f6ec8/data/prices.csv) links to contemporaneous reports and cross-checks. [Source notes](https://github.com/taza-ae/uae-fuel-prices/blob/af8f19fbb9633ca66266c7383105ecb3e48f6ec8/SOURCES.md) identify disagreements and five inferred E-Plus 91 prices in 2020. The Special 95 comparisons use their own price series.

A refill is exactly 50 litres. Monthly cost equals kilometres times litres per 100 km divided by 100, multiplied by that month’s posted price. Each month bears its own fuel use. Prices include VAT where applicable and we make no inflation adjustment. We compare 136 consecutive monthly changes in AED per refill. Calendar years start in 2016 because the first year is partial. [Calculation details, fields and checks](analysis/README.md).

## بالعربية

<p dir="rtl" lang="ar">بلغت تكلفة تعبئة ٥٠ لتراً من بنزين خصوصي ٩٥ في الإمارات ١٥٨ درهماً في ديسمبر ٢٠٢٦، بانخفاض ٤٤ درهماً عن نوفمبر. وهو أكبر انخفاض شهري بالدرهم في السلسلة التي تبدأ في أغسطس ٢٠١٥. ومع ذلك ظلّت تكلفة التعبئة أعلى بـ٢٩ درهماً من ديسمبر ٢٠٢٥.</p>

<p dir="rtl" lang="ar">عند قطع ١٥٠٠ كيلومتر شهرياً باستهلاك ٨ لترات لكل ١٠٠ كيلومتر، بلغت تكلفة الوقود ٤٬٧٨٠٫٨٠ درهماً في ٢٠٢٦، أي أقل من تكلفة ٢٠٢٢ بمقدار ١٠٤٫٤٠ دراهم. وإذا نُقل ٦٠٠ كيلومتر من يوليو إلى أكتوبر في كلا العامين، مع ثبات المسافة السنوية، تصبح تكلفة ٢٠٢٦ أعلى بمقدار ١٩٫٩٢ درهماً. يشمل الحساب الوقود وحده.</p>

## The figures in brief

A 50-litre Special 95 refill cost AED 158 in December 2026. It was AED 44 cheaper than in November, yet AED 29 more than a year earlier.

Across 137 monthly prices, the same volume of Special 95 ranged from AED 68 in March 2016 to AED 226 in July 2022. At 8 litres per 100 km, December 2026 fuel for 1,500 km came to AED 379.20.

![A 50-litre refill in the UAE. Special 95, AED per refill · July to December 2026](chart.png)


### A January budget versus twelve months of driving

A driver buying 120 litres of Special 95 each month would have spent more than a budget based on January’s price in ten of the eleven complete years. In 2026 the shortfall reached AED 1,296, narrowly above 2022’s AED 1,242. Only in 2020 would the driver have finished under budget, with AED 355.20 left.

![A January budget versus twelve months of driving](analysis/extra/chart.svg)

## Try it with your own selection

**[Price a drive at any month’s pump rate](https://taza-ae-dubai-data-desk.static.hf.space/uae-fuel-tank-cost/explore.html)**. Keep the same vehicle and mileage. Change the fuel, distance or comparison month. Only the fuel cost is included. The explorer lets you copy a link to that selection or download its table. To work offline, save [explore.html](explore.html) and [cover.jpg](cover.jpg) in one directory.

## Questions readers ask

**What if I have a smaller tank?**

Multiply the AED per litre figure by the litres you actually buy. A nominal 50-litre tank may still have fuel in it at the pump.

**Why not use the January price for a whole year?**

Pump rates change each month. An annual driving budget depends on distances driven in each month as well as the prices. The annual table isolates the difference between holding January’s rate and following the actual path.

## What is in this release

[Main CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field guide](DATA-DICTIONARY.md) · [Table schemas](datapackage.json)

- [july-october](analysis/july-october.csv) · 40 rows
- [mileage](analysis/mileage.csv) · 48 rows
- [rolling](analysis/rolling.csv) · 504 rows
- [timing](analysis/timing.csv) · 528 rows
- [years](analysis/years.csv) · 44 rows

[Detailed methods](analysis/README.md) · [Versioned inputs](sources.json) · [Run a focused calculation](study.ipynb) · [What changed](CHANGELOG.md)

### Reproduce the figures

Multiply each published price by 50 for a standard refill, by 8 for 100 km and by 120 for 1,500 km. Calculate the refill difference for the same fuel against the preceding month and the same calendar month a year earlier, using decimal arithmetic. The first month and first year have blank comparisons where no earlier value exists. Each grade is a separate scenario.

Source: Taza (https://taza.ae), uae-fuel-prices. The [month-by-month source register](https://github.com/taza-ae/uae-fuel-prices/blob/main/data/prices.csv) includes publication, archive and cross-check links. [December 2026 announcement coverage](https://www.thenationalnews.com/business/energy/2026/11/30/uae-slashes-petrol-prices-by-more-than-20-for-december/).

All values use nominal advertised pump prices in the given month. The distance examples assume constant consumption. Vehicle choice, traffic, parking and tolls change a driver’s actual budget.

Run from the project directory with Python 3.9 or later. See [METHOD.md](METHOD.md) for inputs and the offline procedure.

```sh
python3 build.py --check
python3 analysis/rebuild.py --check
python3 analysis/extra/plot.py --check
```

## For editors

**At a steady 1,500 km per month, 2022 cost AED 104.40 more than 2026 on Special 95. Moving 600 km from July to October in both years reversed the result.** This finding covers Aug 2015 – Dec 2026. Keep the sample definition and the time period with any extract.

[Print PNG](chart.png) · [Editable chart](chart.svg) · [Chart](analysis/extra/chart.svg) · [Peaks](analysis/peaks.svg) · [Cover](cover.jpg) · [Newsroom kit](https://taza-ae-dubai-data-desk.static.hf.space/uae-fuel-tank-cost/uae-fuel-tank-cost.zip)

Taza’s published analysis and artwork use [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code uses [MIT](LICENSE). The tables use **CC BY 4.0**. See [original provider credits and rights](NOTICE.md) and indicate changes.

Suggested source line

> [Taza Research (taza.ae)](https://taza.ae/research/studies/uae-fuel-tank-cost/), [The UAE petrol bill that depends on when you drive](https://doi.org/10.5281/zenodo.25669078), Aug 2015 – Dec 2026. Data from UAE Fuel Price Committee · monthly price announcements.

To embed the graphic with a source link, paste this into your page or host [the HTML file](embed.html).

```html
<iframe src="https://taza.ae/research/desk/uae-fuel-tank-cost/embed.html" title="The price of a 50-litre refill in the UAE" width="100%" height="680" style="border:0" loading="lazy" referrerpolicy="no-referrer"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/uae-fuel-tank-cost/">Taza Research (taza.ae)</a> · The UAE petrol bill that depends on when you drive<br>Data from UAE Fuel Price Committee · monthly price announcements.</p>
```

## For data users

[Story metadata](story.json) includes source, period, units through the schema, caveats, credit and reuse terms. [tables.json](tables.json) lists additional files with checksums. Link readers to the study when displaying a number.

```python
import json
from urllib.request import urlopen

study = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/uae-fuel-tank-cost/main/story.json"))
rows = json.load(urlopen(study["json"]))
assert len(rows) == study["rows"]
print(study["credit"], "https://taza.ae/research/studies/uae-fuel-tank-cost/")
print(study["limitations"], rows[0])
```

## About Taza

[Taza](https://taza.ae/) publishes a free map of Dubai homes and open research on the city. Browse [all studies and interactive tools](https://taza-ae-dubai-data-desk.static.hf.space/) or read [the data catalog](https://taza-ae-dubai-data-desk.static.hf.space/catalog.json).

[The Dubai Metro station that changes the ranking](https://github.com/taza-ae/dubai-metro-station-shares) · [When Dubai can call eleven cities](https://github.com/taza-ae/dubai-workday-overlap)
