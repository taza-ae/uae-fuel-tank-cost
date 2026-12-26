"""Rebuild the supplementary tables and graphic from the local release files."""
import argparse
import csv
import io
from pathlib import Path
from xml.sax.saxutils import escape

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare files without writing")
args = parser.parse_args()
with args.data.open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))


def save(filename, content):
    path = HERE / filename
    if args.check:
        if path.read_bytes() != content.encode():
            raise ValueError(f"Mismatch in {filename}")
    else:
        path.write_bytes(content.encode())


def table(filename, data):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(data[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(data)
    save(filename, buf.getvalue())


def require(condition, message):
    if not condition:
        raise ValueError(message)


ink, muted, line, teal, clay = "#132f3a", "#465e68", "#d7dede", "#006d68", "#bb461e"
art = []


def start(title, description, height=640):
    art.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title description">')
    art.append(f'<title id="title">{escape(title)}</title><desc id="description">{escape(description)}</desc>')
    art.append('<rect width="100%" height="100%" fill="#fcfaf5"/>')
    art.append('<g font-family="Arial, Helvetica, sans-serif">')


def label(x, y, text, size=18, color=ink, weight=400, anchor="start"):
    art.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def rect(x, y, width, height, color):
    art.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{width:.2f}" height="{height:.2f}" fill="{color}"/>')


def finish(filename):
    art.append('</g></svg>')
    save(filename, "\n".join(art) + "\n")
    print("Checked" if args.check else "Built", filename, "and supporting tables")


from decimal import Decimal as D, ROUND_HALF_UP
from itertools import permutations

grades = ("special95", "super98", "eplus91", "diesel")
months = [f"{year}-{m:02}" for year in range(2015, 2027) for m in range(1, 13) if year > 2015 or m >= 8]
prices = {(r["fuel"], r["month"]): D(r["aed_litre"]) for r in rows}
require(len(prices) == len(rows) == len(months) * 4 == 548, "Unexpected price panel")


def money(n):
    return str(n.quantize(D(".01"), rounding=ROUND_HALF_UP))


def profile(fuel, year):
    return [prices[fuel, f"{year}-{m:02}"] for m in range(1, 13)]


def spend(p, km, rate=8):
    return sum(x * y * rate / 100 for x, y in zip(p, km))


annual, rolling, timing, shifts, sensitivity = [], [], [], [], []
for fuel in grades:
    p = [prices[fuel, m] for m in months]
    flat = [1500] * 12
    for i, month in enumerate(months):
        if i >= 11:
            window = p[i-11:i+1]
            total = spend(window, flat)
            rolling.append(dict(fuel=fuel, start=months[i-11], end=month, fuel_aed=money(total)))
            if month.endswith("-12"):
                qs = [sum(window[j:j+3]) * 120 for j in range(0, 12, 3)]
                require(sum(qs) == total, "Annual and quarterly totals differ")
                annual.append(dict(fuel=fuel, year=month[:4], fuel_aed=money(total),
                                   q1_aed=money(qs[0]), q2_aed=money(qs[1]), q3_aed=money(qs[2]), q4_aed=money(qs[3]),
                                   min_refill_aed=money(min(window)*50), max_refill_aed=money(max(window)*50),
                                   january_rate_aed=money(window[0]*1440), difference_aed=money(total - window[0]*1440)))
    for data in (annual, rolling):
        group = [r for r in data if r["fuel"] == fuel]
        for r in group:
            r["rank_by_cost"] = 1 + sum(D(s["fuel_aed"]) > D(r["fuel_aed"]) for s in group)

    for km in (1000, 1500, 2000):
        for rate in (6, 8, 10, 12):
            costs = {f"cost_{y}_aed": money(spend(profile(fuel, y), [km]*12, rate)) for y in (2022, 2025, 2026)}
            sensitivity.append(dict(fuel=fuel, km_per_month=km, litres_per_100km=rate,
                                    litres_per_year=km*12*rate//100, **costs))
    a, b = profile(fuel, 2022), profile(fuel, 2026)
    base = spend(b, flat) - spend(a, flat)
    for i, j in permutations(range(12), 2):
        slope = (b[j] - b[i] - a[j] + a[i]) * D("0.08")
        first = ""
        if slope * base < 0:
            k = int(abs(base) // abs(slope)) + 1
            if k <= 1500:
                first = k
                require((base + slope*k)*base < 0 <= (base + slope*(k-1))*base, "Check crossing")
        timing.append(dict(fuel=fuel, from_month=i+1, to_month=j+1, base_gap_aed=money(base),
                           gap_change_aed_per_km=f"{slope:.4f}", first_km_to_reverse=first))
    for km in (0, 250, 500, 503, 504, 505, 600, 750, 1000, 1500):
        dist = flat.copy()
        dist[6] -= km
        dist[9] += km
        require(sum(dist) == 18000, "Distance changed")
        x, y = spend(a, dist), spend(b, dist)
        shifts.append(dict(fuel=fuel, km_moved=km, july_km=dist[6], october_km=dist[9],
                           cost_2022_aed=f"{x:.4f}", cost_2026_aed=f"{y:.4f}", gap_aed=f"{y-x:.4f}"))

for row in rows:
    m = row["month"]
    i = months.index(m)
    price = prices[row["fuel"], m]
    for factor, key in [(50, "fill_50l_aed"), (8, "per_100km_at_8l_aed"), (120, "per_1500km_at_8l_aed")]:
        require(price * factor == D(row[key]), "Cost mismatch")
    for offset, key in [(1, "monthly_change_aed"), (12, "annual_change_aed")]:
        if i >= offset:
            require((price - prices[row["fuel"], months[i-offset]]) * 50 == D(row[key]), "Change mismatch")
        else:
            require(row[key] == "", "Missing base")
require(min(r["first_km_to_reverse"] for r in timing if r["fuel"] == "special95" and r["first_km_to_reverse"]) == 504,
        "Check timing threshold")
require(annual[10]["fuel_aed"] == "4780.80" and rolling[125]["rank_by_cost"] == 7, "Check annual ranking")
for filename, data in [("years", annual), ("rolling", rolling), ("timing", timing),
                       ("july-october", shifts), ("mileage", sensitivity)]:
    table(filename+".csv", data)

start("Two expensive years, two different peaks",
      "A 50-litre Special 95 refill reached AED 226 in July 2022 and AED 214 in October 2026. Prices were higher in 2026 from September through November.")
label(46, 45, "UAE     /     SPECIAL 95", 17, teal, 700)
label(46, 94, "The most expensive month moved from July to October", 32, ink, 700)
label(46, 132, "AED per 50 litres at monthly pump prices", 20, muted)
for x, color, key in [(747, clay, "2022"), (884, teal, "2026")]:
    rect(x, 121, 32, 5, color)
    label(x + 44, 130, key, 19, color, 700)
for value in (100, 125, 150, 175, 200, 225):
    y = 470 - (value - 100) * 2
    rect(92, y, 892, 1, line)
    label(76, y + 6, value, 17, muted, anchor="end")
for i, mon in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()):
    label(100 + 80*i, 507, mon, 18, ink, 700, "middle")
for year, color in [(2022, clay), (2026, teal)]:
    series = [float(v * 50) for v in profile("special95", year)]
    path = [(100+80*i, 470-(v-100)*2) for i, v in enumerate(series)]
    points = " ".join(f"{x},{y}" for x, y in path)
    art.append(f'<polyline points="{points}" stroke="{color}" stroke-width="4" fill="none" stroke-linejoin="round"/>')
    for (x, y), v in zip(path, series):
        if year == 2022:
            rect(x-6, y-6, 12, 12, color)
        else:
            art.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{color}"/>')
        if v == max(series):
            label(x, y-18, f"AED {v:.0f}", 20, color, 700, "middle")
rect(46, 537, 948, 1, line)
label(46, 577, "The same 1,500 km each month at 8 L/100 km cost AED 104.40 more in 2022.", 21, ink, 700)
label(46, 612, "UAE Fuel Price Committee announcements compiled by Taza  /  Nominal AED", 17, muted)
finish("peaks.svg")
