"""Folsom monthly rainfall from UCSB Climate Hazards Center CHIRPS v3 COGs.
Reads only the Folsom pixel via HTTP range requests - no big downloads.
Writes data/rain.js."""
from concurrent.futures import ThreadPoolExecutor
from common import YEARS, chirps_pixel, save

def fetch(ym):
    year, month = ym
    mm = chirps_pixel(f"monthly/global/cogs/chirps-v3.0.{year}.{month:02d}.cog")
    return {"year": year, "month": month, "mm": mm}

months = [(y, m) for y in YEARS for m in range(1, 13)]
with ThreadPoolExecutor(3) as pool:  # a few at a time, each with a pause
    data = list(pool.map(fetch, months))

save("rain", data)
annual = {y: round(sum(d["mm"] for d in data if d["year"] == y), 1) for y in YEARS}
print("annual totals mm:", annual)
