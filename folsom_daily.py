"""Folsom rainfall on one calendar day across the years, from CHIRPS v3 daily
("sat" version, which uses NASA IMERG satellite data for day-to-day timing).
Usage: python folsom_daily.py [MM-DD]     (default 12-27)
Writes data/daily.js."""
import sys
from datetime import date
from common import YEARS, chirps_pixel, save

day = sys.argv[1] if len(sys.argv) > 1 else "12-27"
month, dom = map(int, day.split("-"))
date(2023, month, dom)  # stops here on an invalid date (or Feb 29)

data = []
for year in YEARS:
    mm = chirps_pixel(f"daily/final/sat/{year}/chirps-v3.0.sat.{year}.{month:02d}.{dom:02d}.tif")
    data.append({"year": year, "mm": mm})
save("daily", {"month": month, "day": dom, "years": data})
print({d["year"]: d["mm"] for d in data})
