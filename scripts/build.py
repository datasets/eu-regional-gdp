"""Build GDP per person by European region (NUTS 0, 1 and 2) from Eurostat table nama_10r_2gdp (Gross domestic
product at current market prices by NUTS 2 region), via Eurostat's JSON-stat API: euros per person, purchasing
power standards (PPS) per person, and PPS per person as a percentage of the EU average.

Writes data/eu-regional-gdp.csv: one row per area and year with any value, with Eurostat's flags (b break in series,
e estimated, p provisional). Standard library only. Run: python3 scripts/build.py
"""
import csv
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10r_2gdp"
       "?unit=EUR_HAB&unit=PPS_EU27_2020_HAB&unit=PPS_HAB_EU27_2020&lang=en")
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COL = {"EUR_HAB": "gdp_per_person_eur", "PPS_EU27_2020_HAB": "gdp_per_person_pps", "PPS_HAB_EU27_2020": "gdp_per_person_pps_eu_pct"}


def level(geo):
    if geo.startswith(("EU", "EA", "EFTA")) or not re.fullmatch(r"[A-Z]{2}[0-9A-Z]{0,2}", geo):
        return "aggregate"
    return {2: "country", 3: "nuts1", 4: "nuts2"}[len(geo)]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    d = json.loads(urllib.request.urlopen(req, timeout=300).read())
    ids, size = d["id"], d["size"]
    assert ids == ["freq", "unit", "geo", "time"], ids
    cats = {k: sorted(d["dimension"][k]["category"]["index"].items(), key=lambda kv: kv[1]) for k in ids}
    labels = d["dimension"]["geo"]["category"]["label"]
    status = d.get("status", {})
    rows = {}
    for flat, v in d["value"].items():
        i, idx = int(flat), []
        for n in reversed(size):
            idx.append(i % n)
            i //= n
        key = {k: cats[k][j][0] for k, j in zip(ids, reversed(idx))}
        geo, year = key["geo"], int(key["time"])
        lvl = level(geo)
        row = rows.setdefault((geo, year), {"geo": geo, "name": labels[geo], "level": lvl,
                                            "country": "" if lvl == "aggregate" else labels.get(geo[:2], ""), "year": year, "flags": set()})
        row[COL[key["unit"]]] = f"{v:g}"
        row["flags"].update(status.get(flat, ""))
    out = sorted(rows.values(), key=lambda r: (r["geo"], r["year"]))
    assert len({r["geo"] for r in out if r["level"] == "nuts2"}) > 200
    assert all(r["country"] for r in out if r["level"] != "aggregate")
    with open(ROOT / "data" / "eu-regional-gdp.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["geo", "name", "country", "level", "year", *COL.values(), "flags"])
        for r in out:
            w.writerow([r["geo"], r["name"], r["country"], r["level"], r["year"], *(r.get(c, "") for c in COL.values()), "".join(sorted(r["flags"]))])
    print(f"{len(out)} rows, {len({r['geo'] for r in out})} areas, {min(r['year'] for r in out)}..{max(r['year'] for r in out)}")


if __name__ == "__main__":
    main()
