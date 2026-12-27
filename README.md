# folsom-weather
Folsom weather analysis and report. 

Data source: https://github.com/chc-ucsb.

Thanks for **Climate Hazards Center (CHC)** https://www.chc.ucsb.edu/.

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
python folsom_daily.py 12-27   # one day, every year   -> data/daily.js
python folsom_temp.py          # hottest day each year -> data/temp.js
```

Then refresh the page. The location and range of years are set in `common.py`.
