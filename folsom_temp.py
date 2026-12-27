"""Folsom temperature history from Open-Meteo archive (ERA5 reanalysis).
Note: UCSB CHC's CHIRTS temperature product ends in 2016, so recent
temperature comes from ERA5 via Open-Meteo's free archive API."""
import json, urllib.request

URL = ("https://archive-api.open-meteo.com/v1/archive?latitude=38.68&longitude=-121.16"
       "&start_date=2016-01-01&end_date=2025-12-31"
       "&daily=temperature_2m_max,temperature_2m_min"
       "&temperature_unit=fahrenheit&timezone=America%2FLos_Angeles")

with urllib.request.urlopen(URL) as r:
    d = json.load(r)["daily"]
rows = list(zip(d["time"], d["temperature_2m_max"], d["temperature_2m_min"]))
hottest = {}
for date, tmax, tmin in rows:
    y = int(date[:4])
    if tmax is not None and (y not in hottest or tmax > hottest[y][1]):
        hottest[y] = (date, tmax)
print("hottest day each year:", hottest)
