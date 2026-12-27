"""Folsom rainfall from UCSB Climate Hazards Center CHIRPS v3 monthly COGs.
Reads only the Folsom pixel via HTTP range requests - no big downloads."""
import json, time
import rasterio

LAT, LON = 38.68, -121.16  # Folsom, CA
BASE = "https://data.chc.ucsb.edu/products/CHIRPS/v3.0/monthly/global/cogs"

def pixel(year, month):
    url = f"/vsicurl/{BASE}/chirps-v3.0.{year}.{month:02d}.cog"
    with rasterio.open(url) as src:
        row, col = src.index(LON, LAT)
        val = float(src.read(1, window=((row, row+1), (col, col+1)))[0, 0])
    return max(val, 0.0)

data = []
for year in range(2016, 2026):
    for month in range(1, 13):
        mm = pixel(year, month)
        data.append({"year": year, "month": month, "mm": round(mm, 1)})
        print(year, month, round(mm, 1), flush=True)
        time.sleep(0.6)  # be polite: ~1 request/sec

json.dump(data, open("folsom_monthly_rain.json", "w"), indent=1)
annual = {y: round(sum(d["mm"] for d in data if d["year"] == y), 1) for y in range(2016, 2026)}
print("annual totals mm:", annual)
