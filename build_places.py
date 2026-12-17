"""Build overlapping 2-degree GeoNames tiles. Python standard library only."""
import json
import math
import shutil
import tempfile
import urllib.request
import zipfile
from collections import defaultdict
from pathlib import Path

SOURCE = "https://download.geonames.org/export/dump/allCountries.zip"
CODES = {b"PPL", b"PPLC", b"PPLA", b"PPLA2", b"PPLA3", b"PPLA4", b"PPLA5", b"PPLL", b"PPLX"}
OUT = Path(__file__).parent / "places" / "v1"


def build(archive):
    tiles = defaultdict(list)
    count = 0
    with zipfile.ZipFile(archive) as data, data.open("allCountries.txt") as rows:
        for row in rows:
            fields = row.split(b"\t", 8)
            if fields[6] != b"P" or fields[7] not in CODES:
                continue
            name = fields[1].decode("utf-8").strip()
            lat, lon = round(float(fields[4]), 5), round(float(fields[5]), 5)
            if not name or len(name) > 200 or not (-90 <= lat <= 90 and -180 <= lon <= 180):
                continue
            # Include neighbours within 4 km, including at the date line.
            dy = 0.037
            dx = min(180, dy / max(0.0001, math.cos(math.radians(abs(lat) + dy))))
            entry = json.dumps([name, lat, lon], ensure_ascii=False, separators=(",", ":")).encode()
            x0 = math.floor((lon + 180 - dx) / 2)
            x1 = min(x0 + 179, math.floor((lon + 180 + dx) / 2))
            for y in range(max(0, math.floor((lat + 90 - dy) / 2)), min(90, math.floor((lat + 90 + dy) / 2) + 1)):
                for x in range(x0, x1 + 1):
                    tiles[y, x % 180].append(entry)
            count += 1
    if count < 3000000 or max(map(len, tiles.values())) > 80000:
        raise ValueError("Unexpected GeoNames dataset")
    expected = set()
    for (y, x), entries in tiles.items():
        path = OUT / str(y) / (str(x) + ".json")
        expected.add(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"[\n" + b",\n".join(sorted(entries)) + b"\n]\n")
    for path in OUT.glob("*/*.json"):
        if path not in expected and path.stem.isdigit() and path.parent.name.isdigit():
            path.unlink()
    print(count, "places,", len(tiles), "tiles, max rows", max(map(len, tiles.values())))


if __name__ == "__main__":
    with tempfile.TemporaryFile() as archive:
        with urllib.request.urlopen(SOURCE, timeout=180) as response:
            shutil.copyfileobj(response, archive)
        build(archive)
