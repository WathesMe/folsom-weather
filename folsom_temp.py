"""Folsom daily temperature and rain history from Open-Meteo archive (ERA5 reanalysis).
Note: UCSB CHC's CHIRTS temperature product ends in 2016, so recent
temperature comes from ERA5 via Open-Meteo's free archive API.
Writes data/temp.js (hottest day each year) and data/daily.js
(every day, as {year: [[[high °F, low °F, rain mm], ...Jan], [...Feb], ...]})."""
import json, urllib.request
from common import LAT, LON, YEARS, save

URL = (f"https://archive-api.open-meteo.com/v1/archive?latitude={LAT}&longitude={LON}"
       f"&start_date={YEARS[0]}-01-01&end_date={YEARS[-1]}-12-31"
       "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
       "&temperature_unit=fahrenheit&precipitation_unit=mm&timezone=America%2FLos_Angeles")

with urllib.request.urlopen(URL, timeout=60) as r:
    d = json.load(r)["daily"]
hottest = {}
every_day = {y: [[] for _ in range(12)] for y in YEARS}
for date, tmax, tmin, rain in zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"],
                                  d["precipitation_sum"]):
    y, m = int(date[:4]), int(date[5:7])
    every_day[y][m - 1].append([tmax, tmin, rain])
    if tmax is not None and (y not in hottest or tmax > hottest[y]["f"]):
        hottest[y] = {"year": y, "date": date, "f": tmax}
save("temp", list(hottest.values()))
save("daily", every_day, compact=True)
print("hottest day each year:", {y: (h["date"], h["f"]) for y, h in hottest.items()})
