[![What has a full tank cost in the UAE since August 2015?](cover.jpg)](https://taza.ae/)

# The price of a 50-litre refill in the UAE

**A 50-litre Special 95 refill cost AED 158 in December 2026. It was AED 44 cheaper than in November, yet AED 29 more than a year earlier.**

Across 137 monthly prices, the same volume of Special 95 ranged from AED 68 in March 2016 to AED 226 in July 2022. At 8 litres per 100 km, December 2026 fuel for 1,500 km came to AED 379.20.

[Download CSV](https://raw.githubusercontent.com/taza-ae/uae-fuel-tank-cost/v1.0.0/data.csv) · [JSON](https://raw.githubusercontent.com/taza-ae/uae-fuel-tank-cost/v1.0.0/records.json) · [Story and credit](story.json) · [Data dictionary](datapackage.json) · [Taza Data Desk](https://taza-ae-dubai-data-desk.static.hf.space/)

![A 50-litre refill in the UAE. Special 95, AED per refill · July to December 2026. Monthly posted prices. The scenario keeps the tank size fixed.](chart.png)

> All values use nominal advertised pump prices in the given month. The distance examples assume constant consumption. Vehicle choice, traffic, parking and tolls change a driver’s actual budget.

## بالعربية

<p dir="rtl" lang="ar">بلغت تكلفة تعبئة ٥٠ لتراً من بنزين خصوصي ٩٥ في ديسمبر ٢٠٢٦ نحو ١٥٨ درهماً، بانخفاض ٤٤ درهماً عن نوفمبر.</p>

## Method

**Aug 2015 – Dec 2026 · 548 rows**

Multiply each published price by 50 for a standard refill, by 8 for 100 km and by 120 for 1,500 km. Calculate the refill difference for the same fuel against the preceding month and the same calendar month a year earlier, using decimal arithmetic. The first month and first year have blank comparisons where no earlier value exists. Each grade is a separate scenario.

Source: Taza (https://taza.ae), uae-fuel-prices. The [month-by-month source register](https://github.com/taza-ae/uae-fuel-prices/blob/main/data/prices.csv) includes publication, archive and cross-check links. [December 2026 announcement coverage](https://www.thenationalnews.com/business/energy/2026/11/30/uae-slashes-petrol-prices-by-more-than-20-for-december/).

### Reproduce the numbers

Run `python3 build.py --check` in the release directory with Python 3.9 or later. The script downloads the public files in [sources.json](sources.json), verifies each SHA-256 and compares both output files byte for byte. Omit `--check` to regenerate them. For an offline rebuild, use `--inputs /path/to/parent` with the named upstream repositories at the specified revisions inside that folder.

## For editors and developers

[Print PNG](chart.png) · [Editable SVG](chart.svg) · [Cover](cover.jpg) · [Live chart](https://taza-ae-dubai-data-desk.static.hf.space/uae-fuel-tank-cost/embed.html) · [Standalone HTML](embed.html)

Taza’s derived tables are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit Taza and the upstream data sources and indicate changes. Taza’s original text and artwork are [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [credits and terms](NOTICE.md) before reuse. Please place a visible source link next to the figures.

> [Taza](https://taza.ae/) · [The price of a 50-litre refill in the UAE](https://github.com/taza-ae/uae-fuel-tank-cost) · UAE Fuel Price Committee · monthly price announcements

Embed the chart on a site or host the single script-free HTML file yourself.

```html
<iframe src="https://taza-ae-dubai-data-desk.static.hf.space/uae-fuel-tank-cost/embed.html" title="The price of a 50-litre refill in the UAE" width="100%" height="680" style="border:0" loading="lazy"></iframe>
```

For a fixed edition, read [story.json](https://raw.githubusercontent.com/taza-ae/uae-fuel-tank-cost/v1.0.0/story.json) first. It includes coverage, units through the schema link, source URLs, limitations and credit. Keep those fields with the records. CSV blanks correspond to JSON null.

```python
import json
from urllib.request import urlopen

story = json.load(urlopen("https://raw.githubusercontent.com/taza-ae/uae-fuel-tank-cost/v1.0.0/story.json"))
rows = json.load(urlopen(story["json"]))
assert len(rows) == story["rows"]
print(story["credit"], story["limitations"], rows[0])
```
