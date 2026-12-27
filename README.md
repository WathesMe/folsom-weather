# folsom-weather
Folsom weather analysis and report. 

## Where the data comes from
The historical data comes from two places:

| Data | Source | Used for |
|---|---|---|
| **Rainfall** | [UCSB Climate Hazards Center (CHC)](https://www.chc.ucsb.edu/), CHIRPS v3 ([GitHub](https://github.com/chc-ucsb)) | Annual totals and average months |
| **Daily weather** | [Open-Meteo](https://open-meteo.com/) archive, ERA5 reanalysis from ECMWF | Hottest day each year; rain, highs and lows on this day in history |

Open-Meteo is a second source because CHC's own temperature product (CHIRTS) ends in 2016, and
because it provides ten years of daily weather in one request. ERA5 is a weather-model estimate,
and its 2016-2025 rain totals for Folsom are about 40% higher than CHIRPS, so the two shouldn't
be compared directly.

The "Today in Folsom" forecast is separate: the page loads it live from the
[US National Weather Service](https://www.weather.gov/) on each visit.

Thanks to the **Climate Hazards Center**, **Open-Meteo** and the **National Weather Service**.

Webpage: 
https://wathesme.github.io/folsom-weather/


## View the page
Double-click `index.html`. It needs the files in `data/`, but no web server.

## Update the data
The scripts write files into `data/`, and `index.html` draws its charts from them.
A browser can't run Python, so run the scripts yourself whenever you want new data:

```
pip install -r requirements.txt
python folsom_rain.py          # monthly rainfall      -> data/rain.js
python folsom_temp.py          # daily weather         -> data/temp.js, data/daily.js
```

Then refresh the page. "This day in history" picks today's date by itself, so it needs
no daily update. The location and range of years are set in `common.py`.
