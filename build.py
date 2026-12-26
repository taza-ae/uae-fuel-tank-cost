"""Rebuild Taza tables from public, revision-pinned source files. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))

def read(index):
    spec = sources[index]
    if args.inputs:
        data = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Source checksum mismatch for " + spec["path"])
    if spec["path"].endswith(".gz"):
        data = gzip.decompress(data)
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig")))

def compute():
    previous = {}
    costs = {}
    for r in read(0):
        m = r["month"]
        for grade in ("special95","super98","eplus91","diesel"):
            price = Decimal(r[grade])
            cost = price*50
            costs[grade,m] = cost
            base = costs.get((grade,str(int(m[:4])-1)+m[4:]))
            change = cost - previous[grade] if grade in previous else None
            previous[grade] = cost
            yield dict(month=m, fuel=grade, aed_litre=float(price), fill_50l_aed=float(cost),
                       monthly_change_aed=float(change) if change is not None else None,
                       annual_change_aed=float(cost-base) if base is not None else None,
                       per_100km_at_8l_aed=float(price*8), per_1500km_at_8l_aed=float(price*120))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Optional folder of local source repositories")
    parser.add_argument("--check",action="store_true",help="Compare output without writing")
    args = parser.parse_args()
    rows = list(compute())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"data.csv":buf.getvalue(), "records.json":json.dumps(rows,ensure_ascii=False,allow_nan=False,indent=2)+"\n"}
    for name, content in outputs.items():
        if args.check:
            if (ROOT/name).read_bytes() != content.encode():
                raise ValueError("Difference in " + name)
        else:
            (ROOT/name).write_bytes(content.encode())
    if args.check:
        print(len(rows), "rows verified")
