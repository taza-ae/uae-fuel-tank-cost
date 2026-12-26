"""Run with Python 3.9+ to draw chart.svg, or with --check to verify it."""
import argparse
import csv
from html import escape
from pathlib import Path

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
parser.add_argument("--input", type=Path, default=here.parent / "years.csv")
args = parser.parse_args()
with args.input.open(encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="#fcfaf5"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, credit):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    result = ("\n".join(svg) + "\n").encode()
    chart = here / "chart.svg"
    if args.check:
        if result != chart.read_bytes():
            raise ValueError("Chart differs")
    else:
        chart.write_bytes(result)

from decimal import Decimal

years = [r for r in rows if r["fuel"] == "special95"]
assert [int(r["year"]) for r in years] == list(range(2016, 2027))
begin(728, "UAE     /     SPECIAL 95     •     2016–2026", "A January fuel budget fell short in 10 of 11 years",
      "Annual cost minus the cost at January’s price all year, in AED. Each month uses 120 litres.")
text(44, 192, "Year", 19, ink, weight=700)
text(317, 192, "Under budget", 20, teal, "end", 700)
text(375, 192, "Over budget", 20, clay, weight=700)
rect(346, 209, 1, 445, muted)
for i, r in enumerate(years):
    gap = Decimal(r["fuel_aed"]) - Decimal(r["january_rate_aed"])
    assert gap == Decimal(r["difference_aed"]) and (gap < 0) == (r["year"] == "2020")
    y, x = 227 + i*41, 346 + float(gap)*.42
    color = clay if gap > 0 else teal
    text(44, y+7, r["year"], weight=700)
    rect(min(346, x), y-3, abs(346-x), 6, color)
    svg.append(f'<circle cx="{x:.2f}" cy="{y}" r="9" fill="{color}"/>')
    text(x + (17 if gap > 0 else -17), y+7, f"{gap:+,.2f}".replace("-", "−"), 20, color, "start" if gap > 0 else "end", 700)
finish(728, "Taza  /  UAE Fuel Price Committee announcements · Nominal AED for 1,440 litres a year.")
