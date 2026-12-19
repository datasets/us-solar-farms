"""Build data/us-solar-farms.csv from the USGS US Large-Scale Solar Photovoltaic Database (archive/raw/uspvdb.zip).
    python3 scripts/build.py        (standard library only; run scripts/fetch.sh first)

One row per facility in the database (1 MW DC or more), with the source's p_* columns renamed to plain names. The zip holds one
CSV whose name carries the version and date (e.g. uspvdb_v4_0_20260414.csv), recorded in archive/version.txt.
Stops if the zip has no CSV, a column is missing, or a case_id repeats.
"""
import csv, io, pathlib, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
COLS = {"case_id": "case_id", "eia_id": "eia_id", "p_name": "name", "p_state": "state", "p_county": "county", "ylat": "latitude",
        "xlong": "longitude", "p_year": "year_online", "p_cap_ac": "capacity_ac_mw", "p_cap_dc": "capacity_dc_mw", "p_area": "area_m2",
        "p_axis": "mounting", "p_sys_type": "system_type", "p_battery": "battery", "p_type": "site_type", "p_agrivolt": "agrivoltaic",
        "p_comm": "community_solar", "p_pwr_reg": "power_region", "p_img_date": "image_date"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


z = zipfile.ZipFile(ROOT / "archive" / "raw" / "uspvdb.zip")
names = [n for n in z.namelist() if n.lower().endswith(".csv")]
if len(names) != 1:
    fail(f"expected one CSV in the zip, found {names}")
rows = list(csv.DictReader(io.StringIO(z.read(names[0]).decode("utf-8-sig"))))
missing = set(COLS) - set(rows[0])
if missing:
    fail(f"missing columns {missing}")
out, seen = [], set()
for r in rows:
    if r["case_id"] in seen:
        fail(f"repeated case_id {r['case_id']}")
    seen.add(r["case_id"])
    o = {new: r[old].strip() for old, new in COLS.items()}
    if o["battery"] not in ("", "batteries") or o["community_solar"] not in ("", "community solar"):
        fail(f"unexpected battery/community label in case {o['case_id']}: {o['battery']!r} {o['community_solar']!r}")
    o["battery"] = "true" if o["battery"] == "batteries" else ""
    o["community_solar"] = "true" if o["community_solar"] == "community solar" else ""
    out.append(o)
out.sort(key=lambda r: int(r["case_id"]))
with open(ROOT / "data" / "us-solar-farms.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(COLS.values()), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
(ROOT / "archive" / "version.txt").write_text(names[0] + "\n")
print(f"data/us-solar-farms.csv: {len(out)} facilities from {names[0]}")
