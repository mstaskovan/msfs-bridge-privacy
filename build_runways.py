"""Build small static runway geometry files from the public-domain OurAirports dump."""
import csv
import io
import json
import re
import urllib.request
from collections import defaultdict
from pathlib import Path

url = "https://raw.githubusercontent.com/davidmegginson/ourairports-data/main/runways.csv"
with urllib.request.urlopen(url, timeout=60) as response:
    rows = csv.DictReader(io.TextIOWrapper(response, encoding="utf-8-sig"))
    groups = defaultdict(lambda: defaultdict(list))
    for row in rows:
        code = row["airport_ident"]
        if row["closed"] != "0" or not re.fullmatch("[A-Z]{2}[A-Z0-9]{2}", code):
            continue
        ends = []
        for side in ("le", "he"):
            ident = row[side+"_ident"].strip().upper()
            if not re.fullmatch(r"(?:0?[1-9]|[12][0-9]|3[0-6])[LRC]?", ident):
                break
            try:
                lat = float(row[side+"_latitude_deg"])
                lon = float(row[side+"_longitude_deg"])
            except ValueError:
                break
            if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                break
            ends.append([re.sub(r"^([1-9])(?=[LRC]?$)",r"0\1",ident),round(lon,7),round(lat,7)])
        if len(ends)==2 and ends[0][1:] != ends[1][1:]:
            groups[code[:2]][code].append(ends)

if sum(map(len,groups.values())) < 5000 or not {"LO","LK","EP","LI"} <= groups.keys():
    raise ValueError("Incomplete runway snapshot")
out = Path(__file__).parent / "runways"
out.mkdir(exist_ok=True)
for prefix, data in groups.items():
    (out / (prefix+".json")).write_text(json.dumps(data,sort_keys=True,separators=(",",":"))+"\n",encoding="ascii")
for path in out.glob("[A-Z][A-Z].json"):
    if path.stem not in groups:
        path.unlink()
print(len(groups), sum(map(len,groups.values())))
